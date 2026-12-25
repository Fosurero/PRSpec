"""Offline regressions for local privacy and release checks."""
import json
import shutil
import subprocess
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest
import yaml
from click.testing import CliRunner

from scripts import check_release as gate
from src.cli import cli
from src.config import Config

ROOT = Path(__file__).resolve().parents[1]
SHA = "a" * 40


@pytest.mark.parametrize("env", ["0", "false", "no", "", "unexpected"])
def test_yaml_guard_cannot_be_weakened(tmp_path, monkeypatch, env):
    config = tmp_path / "config.yaml"
    config.write_text("llm:\n  no_cloud: true\n")
    monkeypatch.setenv("PRSPEC_NO_CLOUD", env)
    monkeypatch.setattr("src.cli.SpecFetcher", Mock(side_effect=AssertionError("unexpected I/O")))
    result = CliRunner().invoke(cli, ["analyze", "-f", str(config), "-p", "meta", "-e", "1559", "-c", "besu"])
    assert result.exit_code == 1 and "--no-cloud" in result.output


@pytest.mark.parametrize(("env", "blocked"), [("0", False), ("1", True), (" YES ", True)])
def test_environment_guard_with_yaml_off(tmp_path, monkeypatch, env, blocked):
    config = tmp_path / "config.yaml"
    config.write_text("llm:\n  no_cloud: false\n")
    monkeypatch.setenv("PRSPEC_NO_CLOUD", env)
    assert Config(str(config)).no_cloud is blocked


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="Linux demo")
@pytest.mark.parametrize("kind", ["fresh", "private", "shared", "file", "symlink"])
def test_demo_checks_cache_before_running_tools(tmp_path, kind):
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    demo = scripts / "demo.sh"
    shutil.copy(ROOT / "scripts/demo.sh", demo)
    cache = tmp_path / ".prspec-demo"
    if kind == "symlink":
        target = tmp_path / "other"
        target.mkdir(mode=0o700)
        cache.symlink_to(target)
    elif kind == "file":
        cache.touch()
    elif kind != "fresh":
        cache.mkdir()
        cache.chmod(0o700 if kind == "private" else 0o755)
    # Stop at the first dependency, without installing or accessing the network.
    stub = scripts / "uv"
    stub.write_text("#!/bin/sh\nexit 42\n")
    stub.chmod(0o700)
    result = subprocess.run(["bash", str(demo)], capture_output=True, text=True,
                            env={"PATH": f"{scripts}:/usr/bin:/bin"})
    if kind in ("fresh", "private"):
        assert result.returncode == 42 and cache.stat().st_mode & 0o777 == 0o700
    else:
        assert result.returncode == 1 and "private .prspec-demo" in result.stderr


@pytest.fixture
def page():
    ci = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())["jobs"]
    versions = ci["test"]["strategy"]["matrix"]["python-version"]
    names = [ci["test"]["name"].replace("${{ matrix.python-version }}", v) for v in versions]
    names.extend(key for key in ci if key != "test")
    return {"total_count": len(names), "jobs": [
        dict(name=name, run_id=27, head_sha=SHA, status="completed", conclusion="success") for name in names
    ]}


def test_workflow_checks_every_job_and_both_tags_before_push(page):
    gate.check_jobs(page, 27, SHA)
    workflow = (ROOT / ".github/workflows/publish.yml").read_text()
    assert workflow.index('check_release.py jobs "$run_id"') < workflow.index("docker build ")
    assert workflow.index('check_release.py tags "${TAG#v}"') < workflow.index("docker push ")


@pytest.mark.parametrize("change", ["missing", "duplicate", "truncated", "wrong-run", "wrong-sha",
                                    "in_progress", "skipped", "failure", "neutral", "cancelled", None])
def test_gate_rejects_incomplete_or_wrong_jobs(page, change):
    jobs = page["jobs"]
    if change == "missing":
        jobs.pop()
        page["total_count"] -= 1
    elif change == "duplicate":
        jobs[-1] = jobs[0]
    elif change == "truncated":
        page["total_count"] += 1
    elif change == "wrong-run":
        jobs[0]["run_id"] += 1
    elif change == "wrong-sha":
        jobs[0]["head_sha"] = "b" * 40
    elif change == "in_progress":
        jobs[0]["status"] = change
    else:
        jobs[0]["conclusion"] = change
    with pytest.raises(SystemExit):
        gate.check_jobs(page, 27, SHA)


AUTH = (200, b'{"token":"fixture"}')
ABSENT = (404, b'{"errors":[{"code":"MANIFEST_UNKNOWN"}]}')


@pytest.fixture
def registry(monkeypatch):
    monkeypatch.setenv("GITHUB_ACTOR", "reviewer")
    monkeypatch.setenv("GH_TOKEN", "unused")
    fake = Mock()
    monkeypatch.setattr(gate, "ghcr_get", fake)
    return fake


def test_gate_probes_commit_then_version(registry):
    registry.side_effect = [AUTH, (404, b'{"errors":[{"code":"NAME_UNKNOWN"}]}'), ABSENT]
    gate.check_tags("owner/prspec", "2.0.0", SHA)
    assert [call.args[0] for call in registry.call_args_list] == [
        "/token?service=ghcr.io&scope=repository:owner/prspec:pull",
        f"/v2/owner/prspec/manifests/sha-{SHA}", "/v2/owner/prspec/manifests/2.0.0"]
    assert registry.call_args.args[1] == "Bearer fixture"


@pytest.mark.parametrize("replies", [
    [(401, b"")], [(200, b"{}")], [AUTH, (200, b"")], [AUTH, ABSENT, (200, b"")],
    [AUTH, ABSENT, (404, b'{"errors":[{"code":"DENIED"}]}')], [AUTH, ABSENT, (404, b"{}")],
    [AUTH, ABSENT, (404, b"html")], [AUTH, ABSENT, (302, b"")], [AUTH, ABSENT, (403, b"")],
    [AUTH, ABSENT, (429, b"")], [AUTH, ABSENT, (503, b"")], [AUTH, ABSENT, TimeoutError()],
])
def test_gate_refuses_existing_or_unverifiable_tags(registry, replies):
    registry.side_effect = replies
    with pytest.raises((SystemExit, json.JSONDecodeError, TimeoutError)):
        gate.check_tags("owner/prspec", "2.0.0", SHA)
