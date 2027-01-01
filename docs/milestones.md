# Grant milestone tracker

PRSpec compares Ethereum execution-client source code with the EIP revisions it implements. This delivery page tracks the five grant milestones and gives reviewers a short, reproducible check of Milestone A: the demo installs the released CLI, checks three Besu constants, then generates a local-model analysis report. Previously recorded runs and release artifacts are linked below.

| Milestone | Planning window (tentative) | Status |
| --- | --- | --- |
| A — Production-ready packaging and docs | December 2026 | ✅ [Accepted January 1, 2027](https://initiatives.thedao.fund/initiative/automated-eip-compliance-checks-for-ethereum-clients#milestones) (published December 25, 2026) |
| B — First client onboarding | January–February 2027 | Planned |
| C — Live pipeline integration and continuous checking | February–March 2027 | Planned |
| D — Multi-client adoption | March–April 2027 | Planned |
| E — Majority client adoption | May–June 2027 | Planned |

Planning windows do not amend the grant agreement. Formal acceptance is confirmed separately by the reviewer.

## A — Production-ready packaging and docs

[Milestone A delivery and evidence](milestone-a.md) is the dedicated reference for this milestone.

### 1. Check the published deliverables

| Acceptance criterion | Evidence |
| --- | --- |
| ✅ CLI, Docker distribution and reproducible build | [PRSpec v2.0.0 release and checksums](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0) · [Docker image and pinned digest](release-2.0.0.md) |
| ✅ Local and API-based integration guide with per-run costs | [Integration guide](integration.md) · [Cost estimates](integration.md#per-run-cost) |
| ✅ Public CI running PRSpec's own tests | [5/5 jobs passed](https://github.com/PRSpec/PRSpec/actions/runs/51776405070): 288 tests passed on each of Python 3.10, 3.12 and 3.13 (2 credential-dependent tests skipped), Docker smoke test passed, and 34 pinned-client witness checks matched (2 unmapped). |

The release and passing CI refer to the same [tagged source commit](https://github.com/PRSpec/PRSpec/commit/0344cd5f198822068cb18820a6b2f1bf957b486d), merged upstream in [PR #30](https://github.com/Fosurero/PRSpec/pull/30). The project-managed publication repository hosts the release and CI.

### 2. Reproduce the sample analysis

On Linux x86-64 with Bash, Git, uv and standard runtime utilities, check out the tagged release and run the documented demo:

```bash
git clone --branch v2.0.0 --depth 1 https://github.com/PRSpec/PRSpec.git
cd PRSpec
./scripts/demo.sh
```

The script sets up an isolated environment, verifies pinned source and model downloads, runs EIP-1559 checks against Besu and performs one real local-model analysis. No GPU, API key or Docker installation is needed. The first run downloads approximately 516 MB of model/server assets plus dependencies; duration depends on the network and CPU.

**Expected result:** all three deterministic checks match; a completed local-model analysis is written to `.prspec-demo/output/` in JSON, Markdown and HTML. The sample demonstrates the analysis pipeline, not model accuracy; findings are candidates for human review.

### 3. Compare with the recorded evidence

- [Fresh clean-checkout reproduction](evidence/2026-12-29/clean-checkout/README.md): full demo completed in **130 seconds**, including setup and downloads; 3/3 witness checks matched and all reports were generated (exit 0).
- [Measured local CPU benchmark and per-run cost](integration.md#measured-local-cpu-example): 43.348 s with cached setup; recorded hardware and $0 model API fees.
- [Recorded sample analysis and demo result](https://github.com/PRSpec/PRSpec/releases/download/v2.0.0/DEMO.md).
- [Passing public CI, all five jobs](https://github.com/PRSpec/PRSpec/actions/runs/51776405070).
- [Clean-runner release verification](https://github.com/PRSpec/PRSpec/actions/runs/51777977890): anonymous image pull by digest, smoke test, wheel checksum and installation.

For the complete setup requirements, alternative local/API configurations, Docker build, troubleshooting and cost calculations, see the [detailed integration and reproduction guide](integration.md). The [full milestone criteria and detailed evidence](milestone-details.md) and [verification record](../VERIFICATION.md#public-ci) remain available for deeper review.

**Review status:** Milestone A was marked complete on January 1, 2027 by [TheDAO](https://initiatives.thedao.fund/initiative/automated-eip-compliance-checks-for-ethereum-clients#milestones), with all three acceptance criteria checked and its evidence linked.
