# PRSpec — Milestone A delivery

**Production-ready packaging and documentation · v2.0.0 · accepted January 1, 2027**

PRSpec compares Ethereum execution-client code against pinned EIP text. The
Milestone A delivery includes an installable CLI, Docker image, reproducible
one-command demo, local and API integration documentation, and public CI.

The [canonical source repository](https://github.com/Fosurero/PRSpec) and the
[official publication repository](https://github.com/PRSpec/PRSpec) are both
maintained by the project. The published release uses
[commit 0344cd5](https://github.com/PRSpec/PRSpec/commit/0344cd5f198822068cb18820a6b2f1bf957b486d),
merged into the canonical repository in [PR #30](https://github.com/Fosurero/PRSpec/pull/30).
The release tag and artifacts remain unchanged.

| Milestone A deliverable | Evidence |
| --- | --- |
| CLI, container and single-command demonstration | [v2.0.0 release and wheel checksums](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0); [published container and final release notes](release-2.0.0.md); [anonymous pull and clean installation](https://github.com/PRSpec/PRSpec/actions/runs/51777977890) |
| Integration guide with per-run costs | [Local and API setup](integration.md); [Gemini, OpenAI and Meta cost estimates](integration.md#per-run-cost); [measured local CPU example](integration.md#measured-local-cpu-example) |
| Public CI running PRSpec's tests | [Five successful jobs at the released commit](https://github.com/PRSpec/PRSpec/actions/runs/51776405070): 288 tests passed on each Python 3.10, 3.12 and 3.13; 2 credential-dependent tests skipped per version; Docker smoke and pinned-client witness jobs passed. |

## Reproduce the demonstration

On Linux x86-64 with Git, Bash, uv and [the runtime prerequisites](integration.md#one-command-from-a-clean-checkout):

```bash
git clone --branch v2.0.0 --depth 1 https://github.com/PRSpec/PRSpec.git
cd PRSpec
./scripts/demo.sh
```

Expected: all three deterministic Besu EIP-1559 witness checks match, followed
by a local-model analysis report (JSON, Markdown and HTML) under
`.prspec-demo/output/`. No cloud API key or GPU is needed. The first run
downloads hashed dependencies and approximately 516 MB of model/server assets.

- [Clean checkout, December 29](evidence/2026-12-29/clean-checkout/README.md):
  130.34 seconds, exit 0, with transcript, reports and checksums.
- [Measured CPU rerun, January 1](evidence/2027-01-01/local-benchmark/terminal.txt):
  43.348 seconds with cached setup, exit 0, three matched witnesses and one
  completed local-model request. Hardware and cost calculation are in
  [the integration guide](integration.md#measured-local-cpu-example).
- The sample demonstrates the execution pipeline. Model findings require
  review; the recorded base-fee candidate is a false positive as described
  in the clean-checkout evidence.

## Review status

Milestone A was marked complete on January 1, 2027 on the [official TheDAO initiative page](https://initiatives.thedao.fund/initiative/automated-eip-compliance-checks-for-ethereum-clients#milestones), with all three acceptance criteria checked and this evidence page linked.
For broader project progress, see the [milestone tracker](milestones.md).
