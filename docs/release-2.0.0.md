# PRSpec 2.0.0 release notes

This MIT-licensed release combines the installed CLI and rulebooks, a non-root
Linux amd64 container, deterministic EIP-1559 and EIP-4844 witnesses, fork-watch,
and optional semantic analysis. [Install, run and estimate costs](integration.md).

The `PRSpec/PRSpec` fork published [v2.0.0](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0) on 25 December 2026 at [`0344cd5f198822068cb18820a6b2f1bf957b486d`](https://github.com/PRSpec/PRSpec/commit/0344cd5f198822068cb18820a6b2f1bf957b486d).
The Python metadata links to the original project. Use the tagged source for wheel reproduction because later README edits change the package metadata.

| Artifact | Immutable reference |
| --- | --- |
| [CLI wheel](https://github.com/PRSpec/PRSpec/releases/download/v2.0.0/prspec-2.0.0-py3-none-any.whl) · [Checksum file](https://github.com/PRSpec/PRSpec/releases/download/v2.0.0/SHA256SUMS) | SHA-256 `fc788a387a452e2d76882c2bb81528d37919429b7243ac0c3409f6895d8a4bd4` |
| [Linux amd64 image](https://github.com/PRSpec/PRSpec/pkgs/container/prspec) | `ghcr.io/prspec/prspec@sha256:ababea5510f76fd17b11100dd2474ec673fcea38d03e8e2137ac2e372967d1b4` |

[Public CI record](../VERIFICATION.md#public-ci) · [Publication](https://github.com/PRSpec/PRSpec/actions/runs/51777621466) · [Anonymous pull and installation](https://github.com/PRSpec/PRSpec/actions/runs/51777977890) · [Demo evidence](https://github.com/PRSpec/PRSpec/releases/download/v2.0.0/DEMO.md)

- The reproducible demo uses pinned Besu and EIP inputs, hashed downloads and
  local CPU inference. No cloud key is needed.
- Model responses must contain a complete structured analysis. JSON now retains
  verification call metadata when available. Failed rounds produce incomplete runs.
- The local transport ignores environment proxies and refuses HTTP redirects.
  Use loopback or a trusted private IP instead of arbitrary internal DNS names.
- Witnesses check only mapped constants and simple expressions. Model findings
  need review. The historical Besu fork pilot does not establish upstream use.

## Maintainer publication checklist

These are the controls used for 2.0.0. Keep that tag and image unchanged. For future releases use a new version and repeat the checks. No model API credentials are needed.

1. With owner approval, use the connected account and confirmed public destination.
   Check packaging URLs if ownership or repository name differs. Review the patch,
   run local checks and use normal branch protection. Run [CI](../.github/workflows/ci.yml)
   on the candidate, then on the approved main commit. Record its public run URL,
   SHA and all job conclusions. Every required job must complete successfully.
2. Once approved for release, verify the checked-out main SHA is identical to the
   green public run and that v2.0.0 is unused. Create an annotated v2.0.0 tag at that
   exact SHA. Push only the reviewed tag. Do not move an existing release tag.
3. Manually dispatch [Publish reviewed PRSpec image](../.github/workflows/publish.yml)
   on main with tag v2.0.0. The workflow checks the tag, successful CI run and all five
   [required jobs](../scripts/check_release.py) on that SHA. A missing, skipped, duplicate
   or unexpected job blocks publication. Update the expected names when changing the matrix.
   After the smoke test and wheel upload, the workflow checks both GHCR tags immediately
   before pushing. Only authenticated [registry](https://github.com/opencontainers/distribution-spec/blob/main/spec.md)
   HTTP 404 responses with a single `MANIFEST_UNKNOWN` or `NAME_UNKNOWN` error allow a push.
   Stop and inspect package access on any ambiguous result, including a first publication.
   This check and the pushes are separate operations. Keep this serialized workflow the
   sole writer during release. A partial push blocks a retry and requires manual review.
   The workflow does not create a GitHub release.
4. Record the registry digest. Verify anonymous pull and repeat the smoke check
   against `ghcr.io/owner/prspec@sha256:DIGEST` in a clean environment. Verify the
   downloaded wheel with `sha256sum -c SHA256SUMS`. Install in a clean environment
   with the runtime lock and run `prspec --version` and the pinned demo.
5. Prepare the release against the existing tag. Attach the wheel, checksum and
   links to the tagged integration guide, immutable image, public CI and demo evidence.
   Publish only after review. Record the public URLs. If a publication step fails,
   check for existing artifacts before retrying.
