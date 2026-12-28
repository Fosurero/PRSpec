# PRSpec 2.0.0 clean-checkout reproduction

**Result: completed successfully (exit 0), 130.34 seconds.** A second clean-checkout run completed on December 29, 2026 (local time; December 28 UTC). This is an additional project-side reproduction, not the grant reviewer's acceptance.

| Item | Observed |
| --- | --- |
| Source | [v2.0.0 release commit](https://github.com/PRSpec/PRSpec/commit/0344cd5f198822068cb18820a6b2f1bf957b486d) |
| Environment | Linux x86-64, CPU-only, fresh checkout, separate empty uv cache and Python install directory |
| CLI | PRSpec 2.0.0; built wheel SHA-256 matched the [published release checksum](../../../release-2.0.0.md) |
| Deterministic witness | 3 passed, 0 failed, 0 incomplete, 0 unmapped |
| Local analysis | One completed request; 26.64 seconds model latency; JSON, Markdown and HTML generated |
| Wall time | 130.34 seconds for the full demo after clone, including Python setup, dependencies, input downloads and model inference |
| Exit code | 0 |

No cloud API key or GPU was used. Exact duration varies by CPU and network.

## Reproduce

```bash
git clone --branch v2.0.0 --depth 1 https://github.com/PRSpec/PRSpec.git
cd PRSpec
time ./scripts/demo.sh
```

Use Linux x86-64 with uv and the [documented runtime prerequisites](https://github.com/PRSpec/PRSpec/blob/v2.0.0/docs/integration.md#one-command-from-a-clean-checkout).

## Evidence

- [Terminal transcript](terminal.txt) (local workspace/cache paths redacted; results unchanged).
- [Deterministic witness output](witness.json) (all three checks passed).
- Local analysis output: [Markdown](analysis.md) · [JSON](analysis.json).
- [SHA-256 checksums for these evidence files](SHA256SUMS).

**Interpretation:** The raw local report is not a vulnerability disclosure. The small model reported a candidate claiming that base-fee logic should use the parent block's gas usage and target. A source inspection of the pinned Besu [`computeBaseFee` implementation, lines 87–111](https://github.com/besu-eth/besu/blob/8f01c7a3200780b00163ab76d544e0ef6646da41/ethereum/core/src/main/java/org/hyperledger/besu/ethereum/mainnet/feemarket/LondonFeeMarket.java#L87-L111) shows these values are already used, so this candidate is a false positive as phrased. The sample demonstrates the execution pipeline, not a claim of overall accuracy or behavioral compliance.

See [Milestone A submission](../../../milestones.md) and [verification record](../../../../VERIFICATION.md).
