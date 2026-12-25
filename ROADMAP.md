# PRSpec roadmap

The [milestone tracker](docs/milestones.md) lists the five delivery criteria, tentative dates and evidence.
The engineering backlog below includes longer-term ideas beyond those commitments.

## Implemented and verified

| Capability | Evidence |
| --- | --- |
| Deterministic witnesses, EIP-1559 + EIP-4844, Besu/Geth/Nethermind | `docs/evidence/2026-11-10/witness-*.md`, `tests/test_witness.py` |
| Fork Watch parameter diff + impact card | `docs/evidence/2026-11-10/fork-watch-4844-2511e0bc.md` |
| Mutation scoreboard with pre-registered criteria + witness column | `docs/evidence/2026-11-10/scoreboard-dry-run.txt` |
| Exit policies for incomplete analyses and findings | `tests/test_fail_closed.py`, `tests/test_witness.py` |
| Local OpenAI-compatible provider + `--no-cloud` guard | `tests/test_v2_providers.py` (real HTTP round trip) |
| Installable package (works outside checkout) | clean-venv smoke test, CI job |

## Work in progress

| Capability | What exists | What is missing |
| --- | --- | --- |
| Gemini live analysis | Upgraded integration (3.8 Flash default, JSON mode, retries, truncation handling, usage metadata), unit-tested; `gemini-live.yml` with a model preference list; one live mutation (M3, 3.6 Flash) | Full scoreboard with sufficient quota, repeated runs and complete usage records |
| LLM scoreboard, other providers | One full Meta Muse Spark run (6 confirmed / 1 flagged / 3 inconclusive, 0 baseline candidates) | Repeats (n > 1), cost per run including verification, same run on Gemini for comparison |
| Besu Pilot Kit | [Fork run](docs/evidence/2026-11-12/besu-fork-e2e/README.md), [historical replay](pilot/besu/DEMO.md) and scoreboard | Client-team trial, additional cases and maintainer feedback |
| Docker image | Non-root build, dependency locks and [smoke test](scripts/docker-smoke.sh) | Approved publication, public digest and anonymous pull check |
| Fork Watch | Constant-level diff | Prose/algorithm-level change detection; automatic watching of merged spec PRs |
| Local models | [CPU demo and cost method](docs/integration.md) with a local server and privacy guard | Broader evaluation on documented hardware |

## Engineering backlog

Ordered by value to client teams, each with a concrete acceptance test.

1. **Executable witnesses (EEST-format) verified against EELS.** For rules that are testable, generate a
   test, require it to pass on the execution-specs reference *before* it is run on clients, and report a
   client failure only with a failing witness. *Done when:* ≥ 5 witnesses for EIP-4844/7691 pass on EELS,
   run on 2 clients via `t8n`/`consume`, with false-positive counts published. Upstreamable to EEST.
2. **Spec-PR watcher (Fork Watch service).** Watch merged PRs in `ethereum/EIPs` and `execution-specs`,
   post an impact card per client (rules changed, files to review, witness result) to an issue or a
   Discord/Matrix channel the team chooses. *Done when:* a month of cards for an active fork (Hegotá)
   with noise measured.
3. **Fork-aware parameter schedules.** Model blob schedules (EIP-7691, EIP-7840, BPO forks) per fork, so
   witnesses check Prague/Osaka/BPO values, not just Cancun. *Done when:* the schedule for every activated
   fork matches all three clients' configs, and a deliberately wrong BPO value is caught.
4. **PR-level CI for client repositories.** Turn the Besu pilot into a reusable GitHub Action with SARIF
   output and a single folded PR comment; paths-filtered so it only runs on spec-relevant files. *Done
   when:* one client team runs it for 4 weeks and reports review effort saved or noise added.
5. **Policy atlas.** Separate consensus rules from txpool/devp2p/RPC policy per client (the distinction
   Besu #10714/#10715 asked for), so policy differences are reported as such, not as bugs.
6. **Reth and Erigon anchors**, plus witness rulebooks for EIP-7702, 2935, 7002, 7251.
7. **Cross-EIP composition checks.** Rules that combine several EIPs (e.g. EIP-7928 BAL with EIP-8253)
   where each EIP alone is fine but the combination is not.
8. **Local-model evaluation.** Same scoreboard, same budget, open-weights models on documented hardware;
   publish accuracy, false positives, time and cost side by side with Gemini.

The earlier M0–M5 engineering outline is preserved in the [November roadmap](https://github.com/Fosurero/PRSpec/blob/6af5271908cf9a8bfe6e74f1d6b776009d531011/ROADMAP.md).
Use [milestones A–E](docs/milestones.md) to track delivery.
