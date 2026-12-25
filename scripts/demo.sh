#!/usr/bin/env bash
# Clean checkout -> installed CLI, real Besu witness and local inference.
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
case "${1:-}" in
  ""|--witness-only) ;;
  *) echo "usage: scripts/demo.sh [--witness-only]" >&2; exit 2 ;;
esac
root=$PWD
work=$root/.prspec-demo
# Never run an interpreter or reuse downloads from a shared or linked cache.
if [[ ! -e $work && ! -L $work ]]; then mkdir -m 700 "$work"; fi
if [[ -L $work || ! -d $work || ! -O $work || $(stat -c '%a' "$work") != 700 ]]; then
  echo 'Expected a private .prspec-demo directory owned by you (mode 0700). Move the old path aside and retry.' >&2
  exit 1
fi
export SOURCE_DATE_EPOCH=1794268800 PIP_DISABLE_PIP_VERSION_CHECK=1
# Sync only this dedicated environment, including on a rerun.
venv=$work/venv
if [[ ! -e $venv ]]; then uv venv --python 3.13.18 "$venv"; fi
"$venv/bin/python" -c 'import sys; sys.exit(sys.version_info[:3] != (3, 13, 18))'
uv pip sync -q --python "$venv/bin/python" --require-hashes --only-binary :all: \
  requirements-build.lock requirements.lock
# Match the release wheel file modes. The enclosing cache stays private.
(umask 022; "$venv/bin/python" -m pip install --no-deps --no-index --no-build-isolation .)
"$venv/bin/python" -m pip check
cd "$work"
export PYTHON_DOTENV_DISABLED=1 PRSPEC_NO_CLOUD=1
unset PYTHONPATH PRSPEC_LOCAL_API_KEY
cli=$venv/bin/prspec
"$cli" --version
printf 'Installed CLI: %s\n' "$cli"

source "$root/scripts/demo-inputs.sh"
"$cli" --no-cloud witness -e 1559 -t besu=besu --eips-dir EIPs --spec-ref "$eips" \
  --json output/witness.json --markdown output/witness.md
if [[ ${1:-} == --witness-only ]]; then exit 0; fi

# Match the model's scope to this file. Keep the full EIP for the witness.
sed -n '152,155p;182,195p' "EIPs/$spec" > output/base-fee.txt
echo "06942614aaace74989c3a2e1cda6e91f1f53411a1fe14feac0b10a9cffdecadf  output/base-fee.txt" | sha256sum --check

if [[ $(uname -sm) != 'Linux x86_64' ]]; then
  echo 'The bundled download path requires Linux x86_64. See docs/integration.md for other servers.' >&2
  exit 1
fi
fetch() {
  if [[ ! -f $1 ]]; then
    echo "Downloading $1..."
    curl --silent --show-error --fail --location --proto '=https' --retry 2 --max-time 900 -o "$1.part" "$2"
    mv "$1.part" "$1"
  fi
  echo "$3  $1" | sha256sum --check
}
fetch llama.tar.gz https://github.com/ggml-org/llama.cpp/releases/download/b13708/llama-b13708-bin-ubuntu-x64.tar.gz \
  547db3d043ef0ceaebd7cd1712b47fdb7031659474bbc95c065efc0cba1a26b3
fetch qwen.gguf https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct-GGUF/resolve/ebb2015119c907b064c512bf053e945850b5875f/qwen2.5-coder-0.5b-instruct-q4_k_m.gguf \
  1d9614638d18024d0fbb36575a15f1302a3adf044df10345688ec4f6e1c4ff32
tar -xzf llama.tar.gz
port=18451
export PRSPEC_LOCAL_BASE_URL="http://127.0.0.1:$port/v1" PRSPEC_LOCAL_MODEL=qwen2.5-coder-0.5b
export PRSPEC_LOCAL_API_KEY
PRSPEC_LOCAL_API_KEY=$("$venv/bin/python" -c 'import secrets; print(secrets.token_hex())')
# Use a per-run loopback credential and stop only our own process on exit.
env -i PATH="$PATH" HOME="$work" LLAMA_API_KEY="$PRSPEC_LOCAL_API_KEY" \
  ./llama-b13708/llama-server --host 127.0.0.1 --port "$port" --alias "$PRSPEC_LOCAL_MODEL" \
  --model qwen.gguf --ctx-size 8192 --parallel 1 --threads 2 --temp 0 --seed 42 \
  --repeat-penalty 1.10 --offline --no-ui > server.log 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true; wait "$server" || true' EXIT
for _ in {1..90}; do
  kill -0 "$server" 2>/dev/null || { echo 'Server failed. See .prspec-demo/server.log' >&2; exit 1; }
  if curl -fs --noproxy 127.0.0.1 --max-time 2 "http://127.0.0.1:$port/health" >/dev/null; then
    echo "Local model review of EIP-1559 lines 152-155 and 182-195. CPU inference may take several minutes."
    "$cli" --no-cloud analyze --provider local --config "$root/demo/local.yaml" \
      --eip 1559 --client besu --source-dir besu --ref "$besu" --spec-file output/base-fee.txt \
      --file "$london" --multi-file --no-verify --output json,markdown,html
    exit 0
  fi
  sleep 1
done
echo 'Server startup timed out. See .prspec-demo/server.log' >&2
exit 1
