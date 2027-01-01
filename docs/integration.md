# Integrate PRSpec 2.0.0

## One command from a clean checkout

Use Linux x86-64, e.g. Ubuntu 24.04, with Bash, Git, curl, tar, gzip, coreutils,
[uv](https://docs.astral.sh/uv/) (reference version 0.13.9), glibc, libstdc++,
OpenSSL 3, libgomp, zlib and libzstd. Allow a few GB of disk and memory.
The CPU demo needs no GPU, API key, Docker or pre-running model. Run from the root of a
trusted checkout on a filesystem supporting Unix permissions. Keep the checkout private
and do not share its cache. The script creates `.prspec-demo` with mode 0700 and refuses
links, other owners or broader permissions. Move any older shared cache aside and start
fresh. Reuse only a cache you created and have kept private.

```bash
./scripts/demo.sh
```

1. Install CPython 3.13.18 if needed and sync hash-checked wheels into
   `.prspec-demo/venv`. Build the checkout without further dependency resolution.
   The installed CLI runs in `.prspec-demo`.
2. Fetch sparse snapshots of [Besu](https://github.com/besu-eth/besu/tree/8f01c7a3200780b00163ab76d544e0ef6646da41)
   and [EIP-1559](https://github.com/ethereum/EIPs/blob/542e62eb129517130b7facc52bbb9a1f333c711e/EIPS/eip-1559.md).
   Verify [commits and all three file hashes](../scripts/demo-inputs.sh). The witness compares 2, 8 and 1,000,000,000
   with constants in LondonFeeMarket.java and GenesisConfig.java. Inspect
   `.prspec-demo/output/witness.json` for line numbers, excerpts, commits and spec hash.
3. Download and verify [llama.cpp b13708](https://github.com/ggml-org/llama.cpp/releases/tag/b13708)
   and [Qwen2.5-Coder-0.5B-Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct-GGUF/tree/ebb2015119c907b064c512bf053e945850b5875f).
   See [demo.sh](../scripts/demo.sh) for the immutable revision and SHA-256 pins.
   Upstream licenses apply to those downloads. Keep TCP 18451 free on loopback.
4. Start the model on 127.0.0.1, submit the exact EIP constants and base-fee
   calculation (lines 152–155 and 182–195) with the full registered LondonFeeMarket.java through `prspec --no-cloud analyze`, and stop the server on exit.
   The excerpt is hashed and saved as `output/base-fee.txt`. Temperature 0, seed 42,
   a repetition penalty of 1.10, an 8,192-token context, JSON schema and 2,048 output tokens
   constrain the request. Verification is off to bound the run to one primary analysis.
   Hardware and model behavior can change the answer. The demo tests the pipeline,
   without establishing model accuracy or behavioral compliance.

Read the newest `.prspec-demo/output/prspec_eip1559_besu_*.json`, Markdown and HTML.
JSON records the supplied client ref, hashes of the UTF-8 text analyzed, model,
latency and reported token counts. Check the exit code and the current timestamp before
using a report. Exit 20 or startup failure is incomplete even if an older report exists.
Inspect `.prspec-demo/server.log` locally. Reruns validate cached inputs. Move
`.prspec-demo` aside for a completely new run. Initial setup needs network access to
Python distributions, PyPI, GitHub and Hugging Face. Use `./scripts/demo.sh --witness-only`
to omit the server and model, including on machines without the native runtime.

## Install the published release

The [project fork](https://github.com/PRSpec/PRSpec/releases/tag/v2.0.0) distributes version 2.0.0 as a wheel and Linux amd64 container.
Use a new directory with uv, Git, curl and sha256sum. The example pins the runtime lock to the tagged source and verifies the wheel before installation.

```bash
git clone --branch v2.0.0 https://github.com/PRSpec/PRSpec.git prspec-2.0.0 || exit 1
test "$(git -C prspec-2.0.0 rev-parse HEAD)" = 0344cd5f198822068cb18820a6b2f1bf957b486d || exit 1
base=https://github.com/PRSpec/PRSpec/releases/download/v2.0.0
curl --fail --location --remote-name "$base/prspec-2.0.0-py3-none-any.whl"
curl --fail --location --remote-name "$base/SHA256SUMS"
echo "fc788a387a452e2d76882c2bb81528d37919429b7243ac0c3409f6895d8a4bd4  prspec-2.0.0-py3-none-any.whl" | sha256sum -c - || exit 1
sha256sum -c SHA256SUMS || exit 1
uv venv --python 3.13.18 .venv
uv pip sync --python .venv/bin/python --require-hashes --only-binary :all: prspec-2.0.0/requirements.lock
uv pip install --python .venv/bin/python --no-index --no-deps prspec-2.0.0-py3-none-any.whl
.venv/bin/prspec --version
```

For the [public image](https://github.com/PRSpec/PRSpec/pkgs/container/prspec), use the verified digest.

```bash
docker run --rm ghcr.io/prspec/prspec@sha256:ababea5510f76fd17b11100dd2474ec673fcea38d03e8e2137ac2e372967d1b4 --version
```

Run `./scripts/demo.sh` inside `prspec-2.0.0` for the [pinned analysis](#one-command-from-a-clean-checkout).
For a byte comparison use that same tagged checkout. Later README changes affect wheel metadata.

## Install and reproduce the release wheel

The release target is CPython 3.13.18 on Linux amd64. Other Python versions in CI
exercise compatibility with independently resolved dependencies. Start at a clean commit.
Use a fixed source epoch, the same tools and permissions when comparing wheel hashes.

```bash
umask 022
export SOURCE_DATE_EPOCH=1794268800
uv venv --python 3.13.18 .venv
uv pip sync --python .venv/bin/python --require-hashes --only-binary :all: requirements-build.lock requirements.lock
.venv/bin/python -m pip wheel --no-index --no-deps --no-build-isolation -w dist .
.venv/bin/python -m pip install --no-index --no-deps dist/prspec-2.0.0-py3-none-any.whl
.venv/bin/python -m pip check
.venv/bin/prspec --version
sha256sum dist/*.whl
```

To intentionally refresh locks, review dependency changes and repeat the release checks.

```bash
uv pip compile --python 3.13.18 --generate-hashes --no-annotate --only-binary :all: pyproject.toml -o requirements.lock
printf 'setuptools==84.2.1\nwheel==0.48.0\npip==26.3.1\n' | uv pip compile --python 3.13.18 --generate-hashes --no-annotate --only-binary :all: - -o requirements-build.lock
```

## Local and API-key paths

Both examples reuse the demo snapshots and send the full EIP, expanding the scope beyond the CPU demo. From the checkout root run these setup lines
after either demo command. Choose one provider below.

```bash
cd .prspec-demo
pin=8f01c7a3200780b00163ab76d544e0ef6646da41
file=ethereum/core/src/main/java/org/hyperledger/besu/ethereum/mainnet/feemarket/LondonFeeMarket.java
args=(--eip 1559 --client besu --source-dir besu --ref "$pin" --spec-file EIPs/EIPS/eip-1559.md
      --file "$file" --multi-file --no-verify --output json,markdown,html)
```

**Local model.** Start a trusted OpenAI-compatible server with JSON support
and enough context for input plus output. Replace the model ID with one that is loaded.
The demo downloads its own model, independent of your server.

```bash
export PRSPEC_LOCAL_BASE_URL=http://127.0.0.1:11434/v1 PRSPEC_LOCAL_MODEL=qwen3-coder:30b
venv/bin/prspec --no-cloud analyze --provider local "${args[@]}"
```

**Meta API.** Only for sources and specs approved for submission to Meta.
Provide `MODEL_API_KEY` through a secret manager in the environment at runtime.
Review your account's rate and spending limits first. This command may incur charges.
Any of `--no-cloud`, `PRSPEC_NO_CLOUD=1` or the loaded configuration's `llm.no_cloud: true`
blocks cloud access. An environment value of `0` no longer overrides a configured guard.
For approved cloud use, select a trusted config with `llm.no_cloud: false`, unset
`PRSPEC_NO_CLOUD` and omit the CLI flag.

```bash
META_MODEL=muse-spark-1.3 venv/bin/prspec analyze --provider meta "${args[@]}"
```

Other providers and environment variables are in the [CLI reference](../README.md#configuration).
Choose an explicit trusted `--config` outside untrusted checkouts. Never expose credentials
to fork jobs, commit .env files, put keys in build arguments or publish raw logs automatically.
Treat source, model replies and reports as untrusted and potentially sensitive.
Protect output, server logs and caches. Review retention policies for your provider.

`--no-cloud` restricts model access to the local provider on loopback, private IPs
or host.docker.internal. Local requests bypass ambient HTTP proxies and redirects.
A private server can still forward information. The guard does not disable public repository
downloads. Supply both local paths to avoid those downloads. Run with restricted egress
if you require isolation. With `--source-dir`, the files on disk are authoritative.
Verify their revision and cleanliness yourself before supplying `--ref` as a label.
Without `--spec-file`, analysis may fetch changing EIP text and an execution-spec diff.

## Docker

BuildKit uses digest-pinned Python 3.13.18 slim and signed Debian snapshots dated
2026-12-19 for Git. Only the snapshot expiry check is disabled.
All wheel downloads require hashes. Installation in the runtime stage has no network.
Build from the repository root. Smoke inputs are public and fetched on the host.

```bash
docker build --platform linux/amd64 -t prspec:2.0.0 .
scripts/docker-smoke.sh prspec:2.0.0
docker build --target wheel --output type=local,dest=dist .
```

If your network uses a private CA, append `--secret id=ca,src=/path/to/combined-ca.pem`
to the build options before the final dot. This provides the CA bundle only to
the relevant build steps. TLS verification stays on.

The image defaults to uid 10001. To save local model reports on Linux as the invoking
non-root user, use a writable output directory and mount input snapshots read-only.
Start your server separately, then run from the checkout root after the witness demo.

```bash
mkdir -p .prspec-demo/reports
docker run --rm --network host --user "$(id -u):$(id -g)" -w /reports \
  -e PRSPEC_LOCAL_BASE_URL=http://127.0.0.1:11434/v1 -e PRSPEC_LOCAL_MODEL=qwen3-coder:30b \
  -v "$PWD/.prspec-demo/besu:/data/besu:ro" -v "$PWD/.prspec-demo/EIPs:/data/EIPs:ro" \
  -v "$PWD/.prspec-demo/reports:/reports" prspec:2.0.0 --no-cloud analyze -p local -e 1559 -c besu \
  --source-dir /data/besu --ref 8f01c7a3200780b00163ab76d544e0ef6646da41 \
  --spec-file /data/EIPs/EIPS/eip-1559.md --multi-file --no-verify \
  --file ethereum/core/src/main/java/org/hyperledger/besu/ethereum/mainnet/feemarket/LondonFeeMarket.java
```

The default report directory in this example is `.prspec-demo/reports/output/` on the host.
For the paid Meta path, use normal container networking, pass only `-e MODEL_API_KEY`
and replace `--no-cloud analyze -p local` with `analyze -p meta`.
For deterministic witnesses use `--network none` as in the smoke script.
Pinned inputs allow rebuilds. Container creation metadata, layers and attestations
can differ across builders. Consume a published image by registry digest.

## Exit codes and scope

| Exit | Interpretation |
| --- | --- |
| 0 | Completed under the selected policy. Inspect status and findings. |
| 1 / 2 | Tool, configuration or usage error. |
| 10 | Witness mismatch, or findings with `--fail-on findings`. Verification counts only confirmed findings. |
| 20 | Missing inputs, unusable model result or failed verification. Takes priority over findings. |

For CI avoid `--fail-on never`. Check all witness statuses, including `UNMAPPED`.
A narrow file selection can miss cross-file logic or flag requirements handled elsewhere.
A model that reports FULL_MATCH alongside findings is shown as UNCERTAIN with
the original candidates preserved. Raw model output is in JSON. Human review remains necessary.

## Per-run cost

Witnesses and the local demo use **$0 in model API fees**. Downloads, local compute,
storage and hosted runner time are separate. To estimate compute, multiply measured
elapsed seconds by your machine's hourly price and divide by 3,600. Time setup and
warm inference separately. No external model is needed to reproduce the estimates below.

The [Meta standard rate card](https://dev.meta.ai/products/meta-model-api) checked
2026-12-25 listed USD per million uncached input / output tokens of $1.25 / $4.25 for
Muse Spark 1.3 and $4 / $20 for Muse Wonder 1.0. For each recorded request multiply
each count by its rate, add the products and divide by 1,000,000. Sum across requests.
These are list-price estimates for recorded workload sizes. No invoice was inspected.

| Historical Besu workload | Model | Input | Output | Estimated USD |
| --- | --- | ---: | ---: | ---: |
| [PR #5786 before fix](evidence/2026-11-10/besu-pr5786/before.json), 3 files, one focused call, verification off | Wonder | 5,961 | 4,229 | 0.108424 |
| [After fix](evidence/2026-11-10/besu-pr5786/after.json), same scope | Wonder | 5,960 | 1,072 | 0.045280 |
| [LondonFeeMarket](evidence/2026-11-10/meta-live/scoreboard/raw/run1-baseline-LondonFeeMarket.json), one primary call | Spark | 9,157 | 5,450 | 0.034609 |
| [Scoreboard](evidence/2026-11-10/meta-live/scoreboard/manifest.json), 22 primary calls, 12 baseline and 10 mutated | Spark | 226,847 | 82,430 | 0.633886 |

Run from the repository root with Python 3.10+.

```bash
e=docs/evidence/2026-11-10
python3 scripts/estimate_cost.py "$e/besu-pr5786/before.json"
python3 scripts/estimate_cost.py "$e/besu-pr5786/after.json"
python3 scripts/estimate_cost.py --primary-only "$e/meta-live/scoreboard/raw/run1-baseline-LondonFeeMarket.json"
python3 scripts/estimate_cost.py --primary-only "$e"/meta-live/scoreboard/raw/run1-*.json
```

The historical scoreboard lacked verification usage. Its subtotal excludes those
calls. With 53 candidates and two rounds, budget up to 106 additional logical requests
before retries. For planning only, assuming the same mean token usage as those
22 primary calls gives about $3.69 for 128 calls. Actual verification prompts include
the claim and can differ substantially. Joint mode makes one primary request,
per-file mode makes one per selected file. Default verification adds two per finding.
Multiple output formats reuse results. Retries and [truncated attempts](evidence/2026-11-10/besu-pr5786/before-truncated.json)
can cost money too. Cached tokens, negotiated discounts, taxes and provider changes affect invoices.

### Gemini and OpenAI API estimates

The default `gemini-3.8-flash` in [config.yaml](../config.yaml) uses the same
analysis input as the other API providers. For approved cloud use, configure
the key with the environment variables in the [CLI configuration reference](../README.md#configuration)
and use `venv/bin/prspec analyze --provider gemini "${args[@]}"` from the
[API example above](#local-and-api-key-paths). The command may incur charges.

The [Gemini standard pricing](https://aistudio.google.com/docs/pricing#gemini-3.8-flash)
effective **2027-01-01** is $1.50 per million uncached input tokens and
$7.50 per million output tokens, including thinking. The alternative
`gpt-6.1-sol` in config.yaml is listed at $2.00 / $10.00 per million
[input / output tokens](https://developers.openai.com/api/docs/models/gpt-6.1-sol)
for standard requests up to 272K input tokens. Both prices were checked
2027-01-01.

| Workload basis (one analysis run, verification off) | Assumed input tokens | Assumed billed output tokens | Gemini estimate (USD) | OpenAI estimate (USD) |
| --- | ---: | ---: | ---: | ---: |
| Focused Besu [historical run](evidence/2026-11-10/besu-pr5786/before.json) | 5,961 | 4,229 | 0.040659 | 0.054212 |
| [LondonFeeMarket baseline](evidence/2026-11-10/meta-live/scoreboard/raw/run1-baseline-LondonFeeMarket.json) | 9,157 | 5,450 | 0.054611 | 0.072814 |
| Planning scenario with additional reasoning allowance | 10,000 | 8,000 | 0.075000 | 0.100000 |

Calculation: `(input_tokens × input_rate + billed_output_tokens × output_rate) / 1,000,000`.
The first two rows reprice recorded workload sizes from Meta; they are not
live Gemini or OpenAI measurements. Provider tokenization, structured
response length and reasoning usage can differ. The planning scenario is
illustrative, not a spending limit. Count all verification requests and
retries separately; inspect provider usage metadata and reconcile the bill
for an actual paid run. API estimates exclude discounts, taxes, caching,
tool charges and runner costs. No paid API request was needed for this estimate.

### Measured local CPU example

On **2027-01-01** the unchanged v2.0.0 tag was run again with the existing
private demo cache (dependencies, model and pinned input files already
downloaded). [Recorded terminal output](evidence/2027-01-01/local-benchmark/terminal.txt)
contains the hardware, version, witness checks, model usage, timing and exit status.

| Item | Observed |
| --- | --- |
| Hardware | Linux x86-64 virtual environment, AMD EPYC 9V74 CPU, 9 logical CPUs visible, 9.7 GiB RAM visible |
| Model | Qwen2.5-Coder-0.5B-Instruct Q4_K_M, llama.cpp CPU inference, 2 inference threads, no GPU |
| Workload | One focused EIP-1559/Besu analysis; deterministic witnesses 3/3 matched |
| Model usage and latency | 1,875 prompt tokens, 200 output tokens; 33.64 s measured inference/request latency |
| Full cached demo wall time | **43.348 s**, exit 0; JSON, Markdown and HTML emitted |
| Model API fees | **$0** (local inference) |
| Illustrative compute cost | **$0.0012 per cached run**, using an assumed $0.10 per machine-hour: 43.348 × 0.10 / 3,600 |

The hourly price is a budgeting assumption, not an invoice or a measured
electricity charge. Replace it with the actual price for your machine;
network, storage and setup are separate. The earlier
[clean-checkout run](evidence/2026-12-29/clean-checkout/README.md)
measured 130.34 s including downloads and setup. Both runs completed; the
small local model's base-fee candidate was a false positive as explained
in that evidence. These timing samples do not establish model accuracy.

For a new supported Meta JSON report use `python3 scripts/estimate_cost.py PATH`.
Inspect `results[].meta` and `results[].issues[].verification.calls[].meta`.
The calculator rejects unknown rates and missing recorded counts. SDK retries and
attempts without responses may have no usage metadata. Reconcile with provider billing.
