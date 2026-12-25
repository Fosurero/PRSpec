"""Release regressions. No paid services or downloads."""
import json
import os
from decimal import Decimal
from pathlib import Path
from unittest.mock import Mock

import pytest
import yaml
from click.testing import CliRunner

from scripts.estimate_cost import estimate
from src.analyzer import AnalysisResult, OpenAIAnalyzer, is_local_url
from src.cli import _exit_code, _run_outcome, cli
from src.verifier import VerificationEngine

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "docs/evidence/2026-11-10"


@pytest.mark.parametrize("args", [["models", "--probe", "anything"], ["analyze", "--provider", "meta"]])
def test_no_cloud_precedes_cloud_or_source_io(monkeypatch, args):
    monkeypatch.delenv("PRSPEC_NO_CLOUD", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "unused")
    monkeypatch.setattr("src.cli.SpecFetcher", Mock(side_effect=AssertionError("source fetch")))
    monkeypatch.setattr("src.analyzer.GeminiAnalyzer", Mock(side_effect=AssertionError("provider")))
    result = CliRunner().invoke(cli, ["--no-cloud", *args])
    assert result.exit_code == 1 and "--no-cloud" in result.output
    assert "PRSPEC_NO_CLOUD" not in os.environ


@pytest.mark.parametrize("url", ["https://public.internal", "https://public.local", "ftp://localhost",
                                 "https://token@127.0.0.1", "http://169.254.169.254", "http://0.0.0.0"])
def test_local_url_rejects_ambiguous_endpoints(url):
    assert not is_local_url(url)


def test_local_transport_ignores_proxy_and_redirects(monkeypatch):
    client = Mock()
    monkeypatch.setattr("openai.DefaultHttpxClient", client)
    monkeypatch.setattr("openai.OpenAI", Mock())
    OpenAIAnalyzer("local", provider_name="local", base_url="http://127.0.0.1:9000/v1")
    client.assert_called_once_with(trust_env=False, follow_redirects=False)


@pytest.mark.parametrize("text", ['{"status":"FULL_MATCH","confidence":99,"issues":[],"summary":"ok"',
                                  '[]', '{}', '{"status":"FULL_MATCH","confidence":101,"issues":[],"summary":"ok"}'])
def test_bad_local_analysis_cannot_pass(text):
    client = Mock()
    choice = Mock(finish_reason="stop")
    choice.message.content = text
    client.chat.completions.create.return_value.choices = [choice]
    analyzer = OpenAIAnalyzer("local", client=client, provider_name="local", json_schema=True)
    result = analyzer.analyze_compliance("s", "c", {})
    assert result.status == "ERROR"
    assert client.chat.completions.create.call_args.kwargs["response_format"]["type"] == "json_schema"


def test_contradictory_model_verdict_is_not_displayed_as_full_match():
    client = Mock()
    choice = Mock(finish_reason="stop")
    choice.message.content = json.dumps({"status": "FULL_MATCH", "confidence": 80, "summary": "ok",
                                         "issues": [{"description": "unexpected", "severity": "LOW"}]})
    client.chat.completions.create.return_value.choices = [choice]
    result = OpenAIAnalyzer("local", client=client).analyze_compliance("s", "c", {})
    assert result.status == "UNCERTAIN" and "FULL_MATCH with findings" in result.summary
    assert result.raw_response == choice.message.content
    assert _exit_code(_run_outcome([result.to_dict()], False), "findings") == 10


def test_verifier_preserves_usage_and_fails_closed(tmp_path):
    meta = {"model": "muse-spark-1.3", "prompt_token_count": 100, "candidates_token_count": 10}
    analyzer = Mock()
    analyzer.analyze_compliance.side_effect = [AnalysisResult("FULL_MATCH", 80, [], "ok", meta=meta),
                                                RuntimeError("sensitive")]
    result = {"file_name": "F", "status": "PARTIAL_MATCH", "issues": [{"description": "x"}], "meta": meta}
    VerificationEngine(analyzer).verify_results([result], "spec", {"F": "code"})
    assert _exit_code(_run_outcome([result], True), "findings") == 20
    calls = result["issues"][0]["verification"]["calls"]
    assert calls == [{"status": "FULL_MATCH", "meta": meta}, {"status": "ERROR"}]
    path = tmp_path / "report.json"
    path.write_text(json.dumps({"results": [result]}))
    with pytest.raises(ValueError):
        estimate([path])
    calls[1] = calls[0]
    path.write_text(json.dumps({"results": [result]}))
    assert estimate([path]) == (3, 300, 30, Decimal("0.0005025"))


def test_cost_examples_use_recorded_tokens_only():
    raw = sorted((EVIDENCE / "meta-live/scoreboard/raw").glob("run1-*.json"))
    assert estimate(raw, primary_only=True) == (22, 226847, 82430, Decimal("0.63388625"))
    with pytest.raises(ValueError, match="verification usage missing"):
        estimate(raw)
    assert estimate([EVIDENCE / "besu-pr5786/before.json"]) == (1, 5961, 4229, Decimal("0.108424"))


def test_ci_and_demo_use_reviewed_pins():
    ci = (ROOT / ".github/workflows/ci.yml").read_text()
    demo = (ROOT / "scripts/demo-inputs.sh").read_text()
    for eip in (1559, 4844):
        book = yaml.safe_load((ROOT / f"src/rules/eip-{eip}.yaml").read_text())
        assert book["spec"]["pinned_ref"] in ci and book["spec"]["pinned_ref"] in demo
        assert all(c["reviewed_at"] in ci for c in book["clients"].values())
        assert book["clients"]["besu"]["reviewed_at"] in demo
