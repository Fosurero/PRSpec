# Grant milestone tracker

PRSpec's five delivery milestones follow the [TheDAO Security Fund initiative](https://initiatives.thedao.fund/initiative/automated-eip-compliance-checks-for-ethereum-clients#milestones).

The windows below are **tentative delivery targets** for planning, not binding deadlines or changes to the grant agreement. They are subject to revision, reviewer availability and client-team coordination. A check marks a verified technical criterion with linked evidence. Formal acceptance is tracked separately. An unchecked item may already have substantial implementation work behind it.

| Milestone | Target window (tentative) | Status |
| --- | --- | --- |
| A — Production-ready packaging and docs | Late December 2026 / early January 2027 | In progress |
| B — First client onboarding | January–February 2027 | Planned |
| C — Live pipeline integration and continuous checking | February–March 2027 | Planned |
| D — Multi-client adoption | March–April 2027 | Planned |
| E — Majority client adoption | May–June 2027 | Planned |

## A — Production-ready packaging and docs

- [ ] Publish the CLI and Docker image using pinned, reproducible builds; provide one documented command that completes an analysis from a clean checkout.
- [x] Publish integration documentation for local models and API-key-based inference, with realistic per-run cost estimates. [Public guide at `b7e11ee`](https://github.com/PRSpec/PRSpec/blob/b7e11ee15c4dbaa869b1abb60503492a33f6cd54/docs/integration.md).
- [x] Demonstrate successful public CI running PRSpec's own test suite. [Candidate run #2](https://github.com/PRSpec/PRSpec/actions/runs/51736193290) passed all five jobs at `b7e11ee`.

See the [integration guide](integration.md), [verification record](../VERIFICATION.md) and [release checklist](release-2.0.0.md).
For subsequent commits, check the exact SHA in [PRSpec/PRSpec release-branch CI](https://github.com/PRSpec/PRSpec/actions/workflows/ci.yml?query=branch%3Arelease%2Fmilestone-a).
A tagged CLI, published image digest and reviewer acceptance remain outstanding.

## B — First client onboarding

- [ ] Obtain public confirmation of a PRSpec trial from one named execution-layer client team.
- [ ] Complete runs in that team's environment against its staging branch and publish a report, redacted as required.
- [ ] Triage initial findings together with that team and publish at least one documented mismatch, spec ambiguity or false-positive case.

The existing [Besu fork pilot](https://github.com/Fosurero/PRSpec/tree/main/docs/evidence/2026-11-12/besu-fork-e2e) is preliminary evidence, not confirmation of a client-team trial.

## C — Live pipeline integration and continuous checking

- [ ] Establish an automated recurring check in the first client's staging/testing pipeline, with public configuration or team confirmation.
- [ ] Publish a triage and false-positive report covering at least one month of automated runs.
- [ ] Merge and release the integration and automation fixes identified through live operation.

## D — Multi-client adoption

- [ ] Obtain public confirmation that at least one additional major execution-layer client team uses PRSpec for recurring pre-release checks.
- [ ] Publish an adoption page with client teams, EIP coverage and public confirmations.
- [ ] Add at least one new EIP or fork during the grant and demonstrate extension end to end.
- [ ] Publish a maintenance plan and a recorded technical walkthrough or workshop.

## E — Majority client adoption

- [ ] Obtain public confirmation that at least three execution-layer client teams, including Geth and Nethermind, use PRSpec as a recurring pre-release check.

Formal acceptance is determined by the grant's designated reviewer. The tracker does not treat a fork-only demonstration, technical conversation, or pending review as adoption or accepted delivery.
