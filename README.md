<p align="center"><img src="docs/assets/prspec-banner.svg" alt="PRSpec — Ethereum specs, checked against client code." width="100%"></p>

**Spec-to-client evidence for Ethereum execution clients.** PRSpec checks Besu, go-ethereum,
Nethermind and Reth source code against the EIP text they implement. It uses deterministic
witnesses where a rule can be checked mechanically, and LLM analysis with adversarial
verification where it cannot. Use pinned inputs to make the source evidence reproducible.

<p>
<a href="https://github.com/PRSpec/PRSpec/actions/workflows/ci.yml?query=branch%3Amain"><img src="https://github.com/PRSpec/PRSpec/actions/workflows/ci.yml/badge.svg?branch=main" alt="PRSpec/PRSpec fork CI on main"></a>
<a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python 3.10+"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT"></a>
<img src="https://img.shields.io/badge/version-2.0.0-informational.svg" alt="2.0.0">
</p>

> **Official publication repository:** [PRSpec/PRSpec](https://github.com/PRSpec/PRSpec) is the project-maintained fork used for official releases, release tags, container images and CI. [Fosurero/PRSpec](https://github.com/Fosurero/PRSpec) remains the canonical source repository.
>
> **[PRSpec 2.0.0](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0)** is available from the official publication repository.
> [Download the CLI wheel](https://github.com/PRSpec/PRSpec/releases/download/v2.0.0/prspec-2.0.0-py3-none-any.whl) · [SHA-256](https://github.com/PRSpec/PRSpec/releases/download/v2.0.0/SHA256SUMS) · [Docker image](https://github.com/PRSpec/PRSpec/pkgs/container/prspec) · [Installation and costs](docs/integration.md#install-the-published-release)
>
> The badge follows fork main. [Fork CI #4](https://github.com/PRSpec/PRSpec/actions/runs/51776405070) passed all five jobs on [the tagged source](https://github.com/PRSpec/PRSpec/commit/0344cd5f198822068cb18820a6b2f1bf957b486d).
> [Verification](VERIFICATION.md#public-ci) · [Milestones](docs/milestones.md)

## Run a pinned analysis

From the root of a clean checkout on Linux x86-64 with Bash, Git, uv, curl, tar,
sha256sum and the [CPU runtime prerequisites](docs/integration.md), run one command.

```bash
./scripts/demo.sh
```

It installs the CLI into an isolated environment, checks three EIP-1559 constants in Besu,
then runs **one real local model request** on the base-fee rule and LondonFeeMarket.java with `--no-cloud`.
First use downloads Python, dependencies, source snapshots and about 516 MB of model/server
assets. No account or cloud model key is required. Inspect `.prspec-demo/output/` for
witness and analysis reports. The small CPU model exercises integration and can make mistakes.
For only the deterministic checks use `./scripts/demo.sh --witness-only`.

[Install or build Docker, change providers, interpret exits and reproduce cost estimates](docs/integration.md).

---

## Besu: real historical PR replay

[Run the focused demo](pilot/besu/DEMO.md): PRSpec analyzed the real Besu PR [#5786](https://github.com/besu-eth/besu/pull/5786) before and after its published fix. The targeted Meta run flagged the known parent-vs-current blob gas issue before the fix and returned no findings on the selected requirement after it. This is one retrospective case, not a new discovery, a proven CI capability, or evidence of overall accuracy. [Method and raw outputs](docs/evidence/2026-11-10/besu-pr5786/README.md).


### End-to-end run on a Besu fork (2026-11-12)

The pilot workflows ran on the fork [`Hardisky/besu`](https://github.com/Hardisky/besu), and a fork-only
workflow recorded a live PRSpec session on a GitHub-hosted runner:
[video](https://github.com/Hardisky/besu/raw/prspec-evidence/runs/43132014617/prspec-besu-live-demo.mp4) (5 min 10 s, real-time screen capture, no cuts or overlays) ·
[terminal transcript](https://github.com/Hardisky/besu/blob/prspec-evidence/runs/43132014617/terminal-transcript.txt) · [all evidence](https://github.com/Hardisky/besu/tree/prspec-evidence/runs/43132014617) ·
[summary](docs/evidence/2026-11-12/besu-fork-e2e/README.md).

| Run | Besu code | Result (Meta `muse-wonder-1.0`, one joint request) |
| --- | --- | --- |
| Fork PR [#1](https://github.com/Hardisky/besu/pull/1) → [pilot run](https://github.com/Hardisky/besu/actions/runs/43131616614) | fork `main` + a comment-only change; 8 mapped EIP-4844 files | FULL_MATCH, 0 findings; job green in 2 min 15 s, never blocks (input 17,953, output 8,895 tokens) |
| Replay before the [#5786](https://github.com/besu-eth/besu/pull/5786) fix | `19c989a6`, 3 files | 5 findings. The HIGH one is the bug #5786 fixed: the header `excessBlobGas` is computed from the current block's blobs and would be double-counted on the next block (input 11,578, output 11,405 tokens, 131.8 s) |
| Replay after the fix | `7605351c`, same 3 files | Excess-blob-gas formula judged to match the spec; the 7 remaining items are mostly requirements that live outside the 3 supplied files (input 11,577, output 8,090 tokens, 78.6 s) |

Limits: Gemini (`gemini-3.8-flash`, then `gemini-3.6-flash`) was tried first and returned
`401 API key not valid` for the fork's secret, so the recorded Meta fallback produced every result. Each
case ran once, model output is not deterministic, the replay is a known public bug rather than a new
discovery, and the pilot has not run inside `besu-eth/besu`.

---

## Why a client team would want this

- **Spec churn is real.** EIP text keeps changing after clients start implementing it. In June
  2023 alone, [one EIP-4844 commit](https://github.com/ethereum/EIPs/commit/2511e0bc3eac7343ff306d246dee0f69d0862498)
  changed three fee-market constants. More recently, Nethermind
  [#14030](https://github.com/NethermindEth/nethermind/issues/14030) was an implementation that kept an
  older EIP-8272 design after the spec moved on. A client can be correct against last month's spec
  and wrong against today's.
- **Client diversity multiplies the work.** Every spec change has to be found in four codebases in four
  languages. PRSpec maps each rule to the file and line in each client, so the question "which of our
  files does this spec PR touch?" has a reproducible answer.
- **It complements, not replaces, existing testing.** EEST and hive test behaviour. PRSpec reads the
  spec and the code *before* a test exists, shows reviewers where to look, and produces candidates
  that a human can turn into tests.
- **Local review.** Deterministic checks need no model. For private code use a trusted loopback
  server and local inputs. [The privacy guard](docs/integration.md#local-and-api-key-paths)
  also permits private-network model servers. It does not block public source downloads.

## What PRSpec does: three layers

| Layer | What it checks | Needs an LLM? | Status |
| --- | --- | --- | --- |
| **Witnesses** (`prspec witness`) | EIP constants and simple derived values (for example `TARGET_BLOB_GAS_PER_BLOCK = target_blobs × GAS_PER_BLOB`) against anchors in client code | No | **Implemented and verified** for EIP-1559 (3 rules) and EIP-4844 (9 rules) on Besu, go-ethereum and Nethermind |
| **Fork Watch** (`prspec fork-watch`) | Parameter-level diff between two EIP revisions, mapped to rules and to the client files to review | No | **Implemented and verified** on real EIP-4844 history. Prose and algorithm changes are not detected yet |
| **Semantic analysis** (`prspec analyze`, `prspec diff`) | Logic and missing checks that cannot be reduced to a constant. Spec and code go to an LLM, with optional adversarial verification and checks against the quoted spec text | Yes (Gemini, OpenAI, Meta Muse, local, Azure/Claude) | **Implemented.** Unit tests cover Gemini. The optional live experiment is configured in [`gemini-live.yml`](.github/workflows/gemini-live.yml) |

Executable witnesses (EEST-format tests checked against the EELS reference before they touch a
client) are **planned, not built**. See [ROADMAP.md](ROADMAP.md).

---

## Verified results (2026-11-10)

Items 1–4 cover key-free checks. Items 5–6 describe historical model calls. Raw outputs are in
[`docs/evidence/2026-11-10/`](docs/evidence/2026-11-10/).

**1. Cross-client witness matrix.** Spec `ethereum/EIPs@542e62eb`. Clients: Besu `8f01c7a3`,
go-ethereum `c863eecb`, Nethermind `8ba0b6d0`. There were **34 checks: 34 matched, 0 mismatched,
0 incomplete**. Two rule/client pairs (`FIELD_ELEMENTS_PER_BLOB` for Besu and Nethermind) have no
anchor yet and are shown as ⚪, not as passes.
[EIP-1559](docs/evidence/2026-11-10/witness-1559.md) · [EIP-4844](docs/evidence/2026-11-10/witness-4844.md)

**2. Historical spec-drift replay.** The three clients' current code was checked against the EIP-4844
text *before* commit `2511e0bc`. Exactly the three constants that the commit changed fail in all three
clients (`BLOB_BASE_FEE_UPDATE_FRACTION`, `TARGET_BLOB_GAS_PER_BLOCK` and `MAX_BLOB_GAS_PER_BLOCK`),
and nothing else does. Fork Watch's impact card for that commit names the same three rules and the
files to review in each client.
[Replay](docs/evidence/2026-11-10/witness-4844-at-2511e0bc-parent.md) ·
[Impact card](docs/evidence/2026-11-10/fork-watch-4844-2511e0bc.md)

This replay runs in one direction: current clients against an old spec. It shows that the mechanism
pinpoints a spec change. It is **not** a claim that PRSpec would have caught a historical client bug.

**3. Besu mutation scoreboard, deterministic column.** 10 realistic EIP-1559/4844 deviations were
pre-registered in [`pilot/besu/mutations.yaml`](pilot/besu/mutations.yaml) and injected in memory into
Besu `8f01c7a3`. Witnesses catch **4 of 10** (M1, M2, M7 and M8, all constant changes) with file and
line. The other 6 are logic changes (a removed `max(1, …)`, rounding, an off-by-one in
`fake_exponential`, a flipped sign, the fork-block base fee and the excess-blob-gas formula). No
constant check can detect those logic changes. The model scoreboard evaluates them separately.
[Output](docs/evidence/2026-11-10/scoreboard-dry-run.txt)

**4. Engineering checks.** On November 10, 210 tests passed and two key-dependent tests were skipped. Ruff passed. A clean install outside the checkout gives `prspec --version` → `2.0.0`. A real HTTP round trip
to a local OpenAI-compatible server passes, and so do the `--no-cloud` guard and the Gemini fail-closed
handling for truncated, blocked, empty and transient-error responses.

**5. Besu mutation scoreboard, LLM column, Meta Muse Spark (one run, not Gemini).** All 10 pre-registered
mutations, `muse-spark-1.3`, verification 2 rounds, 1 run, executed locally with
the same script and pinned commits as the workflow. Pre-registered outcome: **6 confirmed, 1 flagged,
3 inconclusive, 0 missed, 0 errors**. Inconclusive (M4, M8, M10) means the clean baseline already raised a
keyword-matching issue, so the rule does not count the hit. On clean Besu the model raised 33 issues in
12 files and verification refuted all 33, so there are 0 confirmed baseline false-positive candidates.
Primary-pass tokens: 226,847 in / 82,430 out (those historical reports lack verification usage).
Wall time 916 s. Human note, separate from the tool result: in each of the 10 mutated files, a matching
issue describes the injected deviation correctly. n = 1 run on one commit, so this is not a detection rate.
[Scoreboard](docs/evidence/2026-11-10/meta-live/scoreboard/scoreboard.md)

**6. Gemini probes.** Both `gemini-3.6-flash` and `gemini-3.5-flash` answered. `gemini-3.8-flash`
returned 503 "high demand" on every probe on 2026-11-10. A one-mutation smoke run (M3, `gemini-3.6-flash`,
verify 2 rounds) gave **confirmed**, with 2 baseline issue candidates that still need hand triage
([evidence](docs/evidence/2026-11-10/gemini-local-smoke-M3/scoreboard.md)). The full run could not finish with the
then-current free tier, with 20 requests per day per model, and one scoreboard needs about
22 primary calls plus about 2 verification calls per raised issue.

The optional full Gemini scoreboard remains unverified. The [November verification record](VERIFICATION.md)
covers those experiments separately from PRSpec's automated test suite.

---

## CLI

| Command | Purpose | Exit codes |
| --- | --- | --- |
| `prspec witness --eip N -t CLIENT=DIR …` | Deterministic witness matrix | 0 match · 10 mismatch · 20 incomplete |
| `prspec fork-watch --eip N --from A --to B [--check CLIENT=DIR]` | Spec-change impact card | 0 · 10 a checked client disagrees · 20 incomplete |
| `prspec analyze --eip N --client C [--source-dir D \| --ref SHA]` | LLM analysis + verification. `--output json,markdown,html` writes three formats from one analysis. JSON includes the supplied ref, text hashes and provider metadata when available | 0 · 10 findings (`--fail-on findings`) · 20 incomplete · 1 tool error |
| `prspec diff --eip N --clients a,b,c` | Cross-client comparison of LLM results | as `analyze` |
| `prspec models [--probe MODEL]` | Models visible to `GEMINI_API_KEY`, with a one-request probe | |
| `prspec --no-cloud …` | Restrict model destinations. Public source retrieval is separate | |
| `prspec list-eips`, `list-files`, `fetch-spec`, `check-config`, `clear-cache` | Registry and config helpers | |

Incompleteness takes precedence over findings. Avoid `--fail-on never` in CI because it suppresses both exit codes.

### Configuration

`config.yaml` (also shipped inside the package) selects the provider and model. The environment
overrides it.

| Variable | Meaning |
| --- | --- |
| `GEMINI_API_KEY` / `GEMINI_MODEL` | Gemini key and model id (default `gemini-3.8-flash`) |
| `OPENAI_API_KEY` / `OPENAI_BASE_URL` | OpenAI, or an OpenAI-compatible endpoint |
| `PRSPEC_LOCAL_BASE_URL` / `PRSPEC_LOCAL_MODEL` / `PRSPEC_LOCAL_API_KEY` | Local provider |
| `PRSPEC_NO_CLOUD=1` | Same as `--no-cloud` |
| `AZURE_AI_API_KEY` / `AZURE_AI_ENDPOINT` / `AZURE_AI_DEPLOYMENT` | Claude via Azure AI Foundry |
| `MODEL_API_KEY` / `META_MODEL` | Meta Model API key and model id (default `muse-spark-1.3`) |
| `LLM_PROVIDER` | `gemini` · `openai` · `meta` · `local` · `azure` |
| `GITHUB_TOKEN` | Optional, for GitHub rate limits when fetching remote code |

**Gemini model choice.** On 2026-11-10, Google's [models page](https://ai.google.dev/gemini-api/docs/models)
listed `gemini-3.8-flash` and `gemini-3.5-flash-lite` as the recommended models for new projects. It
limited 2.5 to existing users and listed 2.0 Flash as shut down. PRSpec therefore defaults to
`gemini-3.8-flash`. Run `prspec models` to see what *your* key can call. The free tier has quotas, and
Google's pricing page says free-tier content may be used to improve its products. Do not send
unreleased client code through the free tier; use the paid tier or `--provider local`.

---

## CI integration

- **This repository** ([`ci.yml`](.github/workflows/ci.yml)) runs lint, tests on Python 3.10, 3.12
  and 3.13, a CLI check outside the checkout, a Docker build and smoke test, and the key-free witness
  matrix against Besu, go-ethereum and Nethermind at pinned commits. The matrix checks those revisions.
  It does not monitor the clients' default branches.
- **Besu pilot kit** ([`pilot/besu/`](pilot/besu/README.md)) is a read-only, non-blocking workflow pair
  for a client repository. The PR job has no secrets; the LLM job runs from `workflow_run`. It also has a
  baseline config pinned to model and commit, a policy-vs-consensus suppression list, and the mutation
  scoreboard. It tries `gemini-3.8-flash`, then `gemini-3.6-flash`, then Meta `muse-wonder-1.0`, and keeps
  every failed attempt in the artifact and job summary. It ran end to end on a Besu fork on 2026-11-12
  ([above](#end-to-end-run-on-a-besu-fork-2026-11-12)); it has not been run inside `besu-eth/besu`.
- **Live demo recorder** ([`pilot/besu/live-demo/`](pilot/besu/live-demo/README.md)) is a fork-only workflow that
  screen-records a real PRSpec session on a GitHub-hosted runner and publishes the video, terminal
  transcript, reports and a secret-scan manifest to an evidence branch of the fork.
- **Gemini live experiment** ([`gemini-live.yml`](.github/workflows/gemini-live.yml)) uses the repository
  secret `GEMINI_API_KEY`. It is triggered by editing `pilot/live/REQUEST` on `evidence-pilot`, or by
  manual dispatch once the file is on `main`.

## Supported clients and limits

| | go-ethereum | Nethermind | Besu | Reth |
| --- | --- | --- | --- | --- |
| LLM file registry (10 EIPs) | ✅ | ✅ | ✅ | ✅ (7 EIPs) |
| Witness anchors EIP-1559 | 3/3 | 3/3 | 3/3 | — |
| Witness anchors EIP-4844 | 9/9 | 8/9 | 8/9 | — |

Limits, stated plainly:

- Witnesses check constants, not behaviour. A ✅ does not prove compliance.
- Anchors are regular expressions reviewed at the commits listed in each rulebook. When code moves, the
  result becomes ⚠️ incomplete, never ✅.
- EIP-4844 witnesses check **Cancun** values. Later forks change blob parameters (EIP-7691, BPO forks),
  and those are not modelled yet.
- LLM findings are candidates for human review. The verification score is an internal vote, not a
  probability.
- Detection and false-positive rates remain unknown. [Cost estimates](docs/integration.md#per-run-cost) use recorded tokens and dated list prices. One Meta Muse run (n = 1) is published as
  evidence, and the Gemini scoreboard has not run yet.

---

## Public interactions with client teams

These are links to public threads, with what the teams actually said:

- **Nethermind** [#10522](https://github.com/NethermindEth/nethermind/issues/10522): PRSpec flagged
  `FeeCollector` against EIP-1559's burn. The team explained it is an optional extension for other
  chains, not a mainnet deviation. A contributor suggested focusing on type sizes, limits and
  MUST/SHOULD/MAY semantics. That suggestion shaped the witness layer.
- **Ethereum Foundation execution-specs** [#2212](https://github.com/ethereum/execution-specs/issues/2212):
  maintainers advised using fork-to-fork diffs, which PRSpec now does.
- **Besu** [#9850](https://github.com/besu-eth/besu/issues/9850): a maintainer asked for a minimal GitHub
  Actions workflow and a reproducible baseline config. The [pilot kit](pilot/besu/README.md) answers that
  request. Besu also clarified [#10714](https://github.com/besu-eth/besu/issues/10714) and
  [#10715](https://github.com/besu-eth/besu/issues/10715) as pool policy or validation done in another
  layer, and PRSpec's suppression list encodes that.
- **go-ethereum** [#35263](https://github.com/ethereum/go-ethereum/issues/35263): a latent divergence for a
  missing checked-request predeploy, with no mainnet impact because predeploys exist at activation.
  It is fixed upstream in [`26d0b2171`](https://github.com/ethereum/go-ethereum/commit/26d0b2171), and EEST
  covers it. [Write-up](findings/geth-eip7002-missing-code-invalidation.md).

None of these is an endorsement or an adoption decision.

## Related work

The EF Protocol Security [wishlist](https://security.ethereum.org/wishlist) lists "Differential LLMing" and
"LLM Test Generation". EPF Cohort 6 has a
[Differential LLMing](https://github.com/eth-protocol-fellows/cohort-six/blob/master/projects/differential-llming.md)
project. [SpecTrum](https://arxiv.org/pdf/2608.17738) reports consensus-layer divergences, and
[LLM-driven differential testing](https://www.youtube.com/watch?v=btaJkpmFs4s) was presented at Black Hat
Asia 2026. PRSpec's focus is narrower and complementary: pinned, reproducible spec-to-code evidence for
execution clients, with a deterministic layer that does not depend on a model.

## Reproducing the historical demo video

See [`demo/README.md`](demo/README.md). It documents the video build and the raw evidence behind each result. The current final slide points to the pinned CLI demo.

## Roadmap and support

[ROADMAP.md](ROADMAP.md) separates implemented features, work in progress, and planned work.
The roadmap includes executable EEST witnesses verified against EELS, a spec-PR watcher that posts
impact cards, fork-aware blob schedules, a policy atlas, and Reth anchors.

PRSpec is MIT-licensed and maintained by one developer. The
[TheDAO Security Fund initiative](https://initiatives.thedao.fund/initiative/automated-eip-compliance-checks-for-ethereum-clients)
was selected for milestone-based funding, with a matching pledge from the Ethereum Foundation.
Technical evaluation and security disclosure remain independent of funding. Suspected live
vulnerabilities go through each client's private disclosure channel ([SECURITY.md](SECURITY.md)).
The [Giveth project](https://giveth.io/project/prspec-automated-eip-compliance-checker-for-ethereum)
remains available for voluntary contributions.

### Grant milestone progress

| Milestone | Tentative delivery target | Status |
| --- | --- | --- |
| A — Production-ready packaging and docs | Late Dec 2026 / early Jan 2027 | ✅ [Accepted January 1, 2027](https://initiatives.thedao.fund/initiative/automated-eip-compliance-checks-for-ethereum-clients#milestones) |
| B — First client onboarding | Jan–Feb 2027 | Planned |
| C — Live pipeline integration and continuous checking | Feb–Mar 2027 | Planned |
| D — Multi-client adoption | Mar–Apr 2027 | Planned |
| E — Majority client adoption | May–Jun 2027 | Planned |

See the [milestone tracker](docs/milestones.md) for the full checklist and evidence.
These are planning estimates, subject to change and reviewer/client coordination, not contractual deadlines.

The most useful contribution from a client team is technical: run the witness matrix or the pilot
on one PR, and tell us whether it saved review time or added noise.

## Development

```bash
pip install -e ".[dev]"
ruff check . && env -u GEMINI_API_KEY PYTHON_DOTENV_DISABLED=1 python -m pytest -q
```

Layout: `src/` holds the CLI, analyzers, fetchers, witness engine and rulebooks (`src/rules/`).
`scripts/` holds the scoreboard and client fetch scripts, `pilot/` the Besu kit and live request,
`docs/evidence/` dated raw results, and `demo/` the video sources. The full history is in
[CHANGELOG.md](CHANGELOG.md).

## License

MIT. [License](LICENSE) · [Original repository](https://github.com/Fosurero/PRSpec)
