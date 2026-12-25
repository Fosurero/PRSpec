"""Read-only publication checks for the reviewed main commit and GHCR tags."""
import base64
import json
import os
import sys
from http.client import HTTPSConnection

# Keep these exact display names in sync with ci.yml, including all matrix jobs.
REQUIRED = {"test (3.10.22)", "test (3.12.14)", "test (3.13.18)", "docker", "witness-pinned-clients"}
ACCEPT = ", ".join((
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
))


def check_jobs(page, run_id, sha):
    jobs = page["jobs"]
    if (page["total_count"] != len(jobs) or len(jobs) != len(REQUIRED)
            or {job["name"] for job in jobs} != REQUIRED):
        raise SystemExit("Missing, duplicate or unexpected CI jobs. Check the complete matrix.")
    for job in jobs:
        if (job["run_id"] != run_id or job["head_sha"] != sha
                or job["status"] != "completed" or job["conclusion"] != "success"):
            raise SystemExit(f"Required job {job['name']} did not pass on this run and commit.")


def ghcr_get(path, authorization):
    # Fixed HTTPS destination. Never follow redirects or log registry credentials.
    conn = HTTPSConnection("ghcr.io", timeout=20)
    try:
        accept = ACCEPT if path.startswith("/v2/") else "application/json"
        conn.request("GET", path, headers={"Authorization": authorization, "Accept": accept})
        response = conn.getresponse()
        return response.status, response.read()
    finally:
        conn.close()


def check_tags(repository, version, sha):
    basic = base64.b64encode(f"{os.environ['GITHUB_ACTOR']}:{os.environ['GH_TOKEN']}".encode()).decode()
    status, body = ghcr_get(f"/token?service=ghcr.io&scope=repository:{repository}:pull", f"Basic {basic}")
    token = json.loads(body).get("token") if status == 200 else None
    if not isinstance(token, str) or not token.strip():
        raise SystemExit("Cannot authenticate the GHCR preflight.")
    # Probe the version last, immediately before the release push. A generic 404,
    # invalid payload, denied request or transport error must stop publication.
    for tag in (f"sha-{sha}", version):
        status, body = ghcr_get(f"/v2/{repository}/manifests/{tag}", f"Bearer {token}")
        if status == 200:
            raise SystemExit(f"GHCR tag {tag} already exists. Refusing to overwrite it.")
        errors = json.loads(body).get("errors") if status == 404 else None
        if (not isinstance(errors, list) or len(errors) != 1
                or errors[0].get("code") not in ("MANIFEST_UNKNOWN", "NAME_UNKNOWN")):
            raise SystemExit(f"Cannot confirm GHCR tag {tag} is unused (HTTP {status}).")


if __name__ == "__main__":
    mode, value = sys.argv[1:]
    if mode == "jobs":
        check_jobs(json.load(sys.stdin), int(value), os.environ["GITHUB_SHA"])
    elif mode == "tags":
        check_tags(os.environ["GITHUB_REPOSITORY"].lower(), value, os.environ["GITHUB_SHA"])
    else:
        raise SystemExit("Expected jobs or tags.")
