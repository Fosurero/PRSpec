# Next steps

## Release candidate

1. Run the [one-command analysis](docs/integration.md) in a clean checkout. Review the witness output and triage the model result.
2. Match the commit to its [public CI run](https://github.com/PRSpec/PRSpec/actions/workflows/ci.yml?query=branch%3Arelease%2Fmilestone-a). Check all three Python jobs, Docker and the witness matrix. A previous run covers only its own commit.
3. Follow the [publication checklist](docs/release-2.0.0.md) with maintainer approval. Record the wheel checksum, image digest and public guide in the [milestone tracker](docs/milestones.md).

## Evaluation

- Review the [Besu fork pilot](docs/evidence/2026-11-12/besu-fork-e2e/README.md) and [historical PR replay](pilot/besu/DEMO.md) with a client maintainer. A trial in a client team's environment still needs their confirmation.
- Manually triage the 33 baseline candidates from the recorded Meta run. Repeat the experiment and measure verification usage before drawing conclusions about performance or total cost.
- The optional full Gemini comparison requires sufficient quota. Keep keys outside the repository.

See the [engineering backlog](ROADMAP.md) for executable witnesses, fork-aware schedules and other planned work.
