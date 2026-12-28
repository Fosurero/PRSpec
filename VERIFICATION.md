# Verification record

## Public CI

### PRSpec 2.0.0 · 25 December 2026

The [project fork release](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0) and [PR #30](https://github.com/Fosurero/PRSpec/pull/30) share commit [`0344cd5f198822068cb18820a6b2f1bf957b486d`](https://github.com/PRSpec/PRSpec/commit/0344cd5f198822068cb18820a6b2f1bf957b486d).
[CI #4](https://github.com/PRSpec/PRSpec/actions/runs/51776405070) ran on `PRSpec/PRSpec` main at that SHA. [Fosurero/PRSpec run #43](https://github.com/Fosurero/PRSpec/actions/runs/51775072697) stopped before any steps ran.
The results below cover the tagged source. This documentation update came later.

| Fork job | Verified result |
| --- | --- |
| [Python 3.10.22](https://github.com/PRSpec/PRSpec/actions/runs/51776405070/job/160065465044) | 288 passed, 2 skipped |
| [Python 3.12.14](https://github.com/PRSpec/PRSpec/actions/runs/51776405070/job/160065464881) | 288 passed, 2 skipped |
| [Python 3.13.18](https://github.com/PRSpec/PRSpec/actions/runs/51776405070/job/160065464967) | 288 passed, 2 skipped |
| [Docker](https://github.com/PRSpec/PRSpec/actions/runs/51776405070/job/160065465039) | Smoke test passed as uid 10001 |
| [Pinned clients](https://github.com/PRSpec/PRSpec/actions/runs/51776405070/job/160065465021) | 34 matches, two unmapped, zero failures or incomplete checks |

The [publisher](https://github.com/PRSpec/PRSpec/actions/runs/51777621466) built the wheel and pushed both image tags.
A [clean runner](https://github.com/PRSpec/PRSpec/actions/runs/51777977890/job/160070541659) verified the image source and revision after an anonymous pull by digest, ran the smoke test, checked wheel hashes and ran the installed CLI.
The [release assets](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0) matched the reviewed checksums after public download.
See [immutable references](docs/release-2.0.0.md) and the [local Besu report](https://github.com/PRSpec/PRSpec/releases/download/v2.0.0/DEMO.md). The model's one claim appears to be a false positive.

### Fresh clean-checkout reproduction · December 29, 2026 (local time)

The full tagged-release `./scripts/demo.sh` run completed in **130.34 seconds** after clone, using a new checkout and empty uv cache/Python install directory on Linux x86-64. All three deterministic checks matched; a real local-model request produced the three report formats and exited 0. The raw model candidate was a false positive as phrased, not a confirmed vulnerability. [Reproduction record, output and transcript](docs/evidence/2026-12-29/clean-checkout/README.md).

### Earlier candidate runs

[Run #3](https://github.com/PRSpec/PRSpec/actions/runs/51736440769) passed all five jobs at [`9ca0845`](https://github.com/PRSpec/PRSpec/commit/9ca08454c61d9844d97a3b7c91124c197b7c2078) before the merge.

[Candidate run #2](https://github.com/PRSpec/PRSpec/actions/runs/51736193290) passed all five jobs on
[`PRSpec/PRSpec` at `b7e11ee`](https://github.com/PRSpec/PRSpec/commit/b7e11ee15c4dbaa869b1abb60503492a33f6cd54)
on `release/milestone-a`. The [integration guide for that revision](https://github.com/PRSpec/PRSpec/blob/b7e11ee15c4dbaa869b1abb60503492a33f6cd54/docs/integration.md)
covers the separate local model demo, API-key use and estimated costs.

| Public job | Result |
| --- | --- |
| [Python 3.10.22](https://github.com/PRSpec/PRSpec/actions/runs/51736193290/job/159936280282) | 288 passed, 2 skipped |
| [Python 3.12.14](https://github.com/PRSpec/PRSpec/actions/runs/51736193290/job/159936280239) | 288 passed, 2 skipped |
| [Python 3.13.18](https://github.com/PRSpec/PRSpec/actions/runs/51736193290/job/159936280291) | 288 passed, 2 skipped |
| [Docker](https://github.com/PRSpec/PRSpec/actions/runs/51736193290/job/159936280376) | Built and ran the CLI as uid 10001. All three Besu witness checks matched. |
| [Pinned clients](https://github.com/PRSpec/PRSpec/actions/runs/51736193290/job/159936279938) | All mapped checks matched for both EIPs. The job uploaded the witness matrix. |

[Earlier baseline run #1 on PRSpec/PRSpec](https://github.com/PRSpec/PRSpec/actions/runs/51710333670) passed all five jobs on
[`release/milestone-a` at `9da18b7`](https://github.com/PRSpec/PRSpec/commit/9da18b79ce58136361ac583021141852ddecde4b).
The three Python jobs each reported 233 passed and two skipped. [Python 3.13 job](https://github.com/PRSpec/PRSpec/actions/runs/51710333670/job/159852728467) ·
[Docker](https://github.com/PRSpec/PRSpec/actions/runs/51710333670/job/159852728215) · [witness matrix](https://github.com/PRSpec/PRSpec/actions/runs/51710333670/job/159852727922).

The [Besu fork demonstration](docs/evidence/2026-11-12/besu-fork-e2e/README.md) is a separate workflow. It provides no evidence of client-team adoption.

## November 10, 2026 snapshot

The commands below support the README's historical results. The initial environment used
Linux, Python 3.13, google-genai 3.0.0, openai 3.48.0, ruff (from `.[dev]`), 2026-11-10 UTC.
Docker, Gemini credentials and GitHub write access were unavailable during the initial key-free checks. Later probes and pushes are listed separately.

## Pinned sources

| Source | Commit |
| --- | --- |
| ethereum/EIPs | `542e62eb129517130b7facc52bbb9a1f333c711e` |
| besu-eth/besu | `8f01c7a3200780b00163ab76d544e0ef6646da41` |
| ethereum/go-ethereum | `c863eecbddb2c9db2cd2f07bb1db80740d75a5b3` |
| NethermindEth/nethermind | `8ba0b6d05ea0b036524658f5ba1b6d14afd8f20e` |
| EIP-4844 change used for replay | `2511e0bc3eac7343ff306d246dee0f69d0862498` (parent `be27fce3a363685642daf1dbe8d294d69a31a063`) |

```bash
scripts/fetch_clients.sh /tmp/clients 8f01c7a3200780b00163ab76d544e0ef6646da41 \
  c863eecbddb2c9db2cd2f07bb1db80740d75a5b3 8ba0b6d05ea0b036524658f5ba1b6d14afd8f20e \
  542e62eb129517130b7facc52bbb9a1f333c711e
```

## Results

| # | Command | Result | Artifact |
| --- | --- | --- | --- |
| 1 | `ruff check .` | All checks passed | — |
| 2 | `python -m pytest -q` (no keys exported) | 210 passed, 2 skipped (need a Gemini key) | — |
| 3 | clean venv, `pip install .`, `cd /tmp && prspec --version` | `PRSpec, version 2.0.0`; `prspec witness --eip 1559 --list` works (rulebooks shipped) | — |
| 4 | `prspec witness --eip 1559 -t besu=… -t go-ethereum=… -t nethermind=… --eips-dir …` | 9 ✅, exit 0 | `docs/evidence/2026-11-10/witness-1559.{md,json}` |
| 5 | same for `--eip 4844` | 25 ✅, 2 ⚪ (no anchor), exit 0 | `witness-4844.{md,json}` |
| 6 | `prspec witness --eip 4844 … --spec-ref 2511e0bc^` | 3 ❌ per client (UPDATE_FRACTION, TARGET, MAX), exit 10 | `witness-4844-at-2511e0bc-parent.{md,json}` |
| 7 | `prspec fork-watch --eip 4844 --from 2511e0bc^ --to 2511e0bc` | 3 changed constants → 3 rules → files in 3 clients | `fork-watch-4844-2511e0bc.{md,json}` |
| 8 | `python scripts/mutation_scoreboard.py --besu-dir /tmp/clients/besu --dry-run --eips-dir /tmp/clients/EIPs` | all 10 mutations apply exactly once; witness catches M1, M2, M7, M8 | `scoreboard-dry-run.txt`, `scoreboard-dry-run/` |
| 9 | `tests/test_v2_providers.py::test_local_provider_end_to_end_over_http` | real HTTP POST `/v1/chat/completions` via the openai SDK to a local server, parsed | — |
| 10 | `tests/test_v2_providers.py` Gemini tests | truncated (`MAX_TOKENS`), `SAFETY`, empty → `ERROR`; 503 retried; auth error not retried; temperature omitted; JSON mode on | — |
| 11 | `tests/test_v2_providers.py::test_no_cloud_guard` | Gemini refused; non-private local URL refused; 127.0.0.1 allowed | — |
| 12 | Action pins in workflows | resolved with `git ls-remote` against `actions/*` tags (checkout v7.0.1, setup-python v7.1.0, upload-artifact v7.0.2) | — |

## Meta Muse live smoke test (2026-11-10)

A real PRSpec `meta` analyzer call sent only a synthetic rule and a synthetic Python snippet to
`muse-spark-1.3`. The rule required rejecting nonces above 3; the code incorrectly accepted 4.
The structured response returned `PARTIAL_MATCH` with one issue and identified the off-by-one error.
Usage reported: 536 prompt tokens and 1,116 completion tokens; 12.59 s. This single example is
not a benchmark or evidence of production accuracy. A separate connectivity test returned `OK`
(12 prompt / 16 completion tokens). `pytest -q`: 210 passed, 2 skipped; `ruff check .` clean.

## Live LLM runs, 2026-11-10

All runs used `scripts/mutation_scoreboard.py` at the pinned Besu `8f01c7a3` and EIPs `542e62eb`, with
sources from `scripts/fetch_clients.sh` (after the sparse-path fix in `b978857`). Keys came from the
environment only and were never written to the repository.

| # | Command (summary) | Result | Artifact |
| --- | --- | --- | --- |
| 13 | `prspec models` + direct one-line probes | listing OK; `gemini-3.8-flash` 503 "high demand" (every attempt); `gemini-3.7-flash` 504; `gemini-3.6-flash` OK, later 429 free-tier daily quota (20 requests/model/day); `gemini-3.5-flash` OK (`model_version` `gemini-3.6-flash`) | `docs/evidence/2026-11-10/gemini-probe-local/` |
| 14 | scoreboard `--only M3 --provider gemini`, `GEMINI_MODEL=gemini-3.6-flash`, verify 2 rounds | M3 confirmed; 2 baseline candidates, not triaged; 79,451 prompt / 1,511 output / 11,254 thinking tokens (primary pass); 211.5 s | `docs/evidence/2026-11-10/gemini-local-smoke-M3/` |
| 15 | scoreboard, all 10, `--provider meta`, `META_MODEL=muse-spark-1.3`, verify 2 rounds, 1 run, 2 workers | confirmed 6, flagged 1, inconclusive 3, missed 0, errors 0; baseline 33 raw issues in 12 files, all REFUTED → 0 candidates; 226,847 in / 82,430 out (primary pass); 916 s | `docs/evidence/2026-11-10/meta-live/` |
| 16 | `ci.yml` job `witness-live-clients`, run locally (`fetch_clients.sh` at default branches; Besu `6d134c0e`) | EIP-1559 9 ✅; EIP-4844 25 ✅, 2 ⚪; exit 0 | — |
| 17 | `demo/build_video.py --live docs/evidence/2026-11-10/meta-live` | `prspec-2.0-demo-meta.mp4`, 84 s, 1920×1080 H.264, no audio; frames sampled every 5 s from the encoded file and checked | `demo/out/` (not in Git) |

Human review of run 15 (not a tool result): in each of the 10 mutated files, a keyword-matching issue
describes the injected deviation correctly; M1's was DISPUTED by verification. Cost of run 15 at the
published Spark prices (1.25 USD/M in, 4.25 USD/M out) is about 0.63 USD for the primary pass. The roughly
two verification calls per raised issue were not metered in that experiment. See [cost estimates and exclusions](docs/integration.md#per-run-cost).

## GitHub Actions, 2026-11-10

Push `ae66a3e..f3c2f7a` to `evidence-pilot` triggered CI run `42772789938` and Gemini live run
`42772789877`. Every job failed before its first step with the annotation "The job was not started because
your account is locked due to a billing issue." No step ran, so the CI, Docker and repository-secret
results could not be verified from those runs.

## Limits of the November 10 runs

| Item | Limitation at the time | Original verification path |
| --- | --- | --- |
| Gemini scoreboard numbers | 3.8 Flash 503; free-tier key allows 20 requests/model/day; only M3 ran | `.github/workflows/gemini-live.yml` → `docs/evidence/<date>/gemini-live/` |
| Repository-secret `GEMINI_API_KEY` | Jobs did not start | `prspec models --probe` step in the same workflow |
| Docker build | no daemon; Actions blocked | `ci.yml` job `docker` |
| Witness matrix on default branches in Actions | Job did not start. See local result in row 16 | `ci.yml` job `witness-live-clients` |
| Inference quality of any local model | No model available in that environment | [Local evaluation plan](ROADMAP.md#engineering-backlog) |
