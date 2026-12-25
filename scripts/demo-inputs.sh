#!/usr/bin/env bash
# Sourced in the demo work directory by the CLI and Docker smoke scripts.
besu=8f01c7a3200780b00163ab76d544e0ef6646da41
eips=542e62eb129517130b7facc52bbb9a1f333c711e
london=ethereum/core/src/main/java/org/hyperledger/besu/ethereum/mainnet/feemarket/LondonFeeMarket.java
genesis=config/src/main/java/org/hyperledger/besu/config/GenesisConfig.java
spec=EIPS/eip-1559.md
checkout() {
  local name=$1 repo=$2 sha=$3
  shift 3
  if [[ ! -e $name ]]; then
    git init -q "$name"
    git -C "$name" remote add origin "https://github.com/$repo.git"
    git -C "$name" sparse-checkout set --no-cone "$@"
    git -C "$name" fetch -q --no-tags --depth=1 --filter=blob:none origin "$sha"
    git -C "$name" checkout -q --detach "$sha"
  fi
  if [[ $(git -C "$name" rev-parse HEAD) != "$sha" || -n $(git -C "$name" status --porcelain) ]]; then
    echo "Expected clean $name at $sha. Move $PWD/$name aside to retry." >&2
    exit 1
  fi
}
checkout besu besu-eth/besu "$besu" "$london" "$genesis"
checkout EIPs ethereum/EIPs "$eips" "$spec"
sha256sum --check <<HASHES
4460ad966a22d8501e12d75165c2c784c61748d8128229f115ebac1bfccac59f  EIPs/$spec
ecfbf90b94d89d69d793b977a94eb8505f7765d184ee6480731112d7a22d6da0  besu/$london
ea999e57b68ed679fc30f050df91ee5e735bb39e3e41e4dacf79936a932f257f  besu/$genesis
HASHES
