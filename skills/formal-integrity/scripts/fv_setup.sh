#!/usr/bin/env bash
# 形式検証ツールチェーンを版固定で導入する（ローカル用 GitHub Actions は使わない）
#   Lean 4.37.0（elan 経由 取得できなければ GitHub リリースを SHA-256 照合して導入）
#   Quint 0.35.0 / tsx 4.23.16（npm 完全一致版）
#   TLC tla2tools 1.7.4（GitHub リリース SHA-256 照合）
# 導入先: elan は ~/.elan  その他は FV_TOOLS（既定 /opt/fvtools）
set -euo pipefail
LEAN_VERSION=4.37.0
LEAN_LINUX_SHA256=7b808df6098591a7f3ce1d473e7a6d55043683fc9fb35242db744ce871f25a43
QUINT_VERSION=0.35.0
TSX_VERSION=4.23.16
TLA_VERSION=1.7.4
TLA_SHA256=936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88
FV_TOOLS="${FV_TOOLS:-/opt/fvtools}"
export PATH="$HOME/.elan/bin:$PATH"

if ! command -v elan >/dev/null; then
  tmp=$(mktemp -d); curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o "$tmp/elan-init.sh"
  sh "$tmp/elan-init.sh" -y --default-toolchain none
fi
TC="leanprover/lean4:v$LEAN_VERSION"
if ! elan toolchain list | grep -qx "$TC"; then
  if ! elan toolchain install "$TC"; then
    echo "elan の配布元に届かないので GitHub リリースから導入する"
    case "$(uname -s)-$(uname -m)" in
      Linux-x86_64) asset="lean-$LEAN_VERSION-linux.tar.zst"; sha="$LEAN_LINUX_SHA256";;
      *) echo "この OS は elan toolchain install $TC を使う"; exit 1;;
    esac
    tmp=$(mktemp -d)
    curl -sSfL -o "$tmp/$asset" "https://github.com/leanprover/lean4/releases/download/v$LEAN_VERSION/$asset"
    echo "$sha  $tmp/$asset" | sha256sum -c -
    mkdir -p "$FV_TOOLS"
    if command -v zstd >/dev/null; then tar --zstd -xf "$tmp/$asset" -C "$FV_TOOLS"
    else python3 -m pip install --quiet zstandard && python3 -I -c '
import sys,tarfile,zstandard
with open(sys.argv[1],"rb") as f:
  with tarfile.open(fileobj=zstandard.ZstdDecompressor().stream_reader(f),mode="r|") as t: t.extractall(sys.argv[2],filter="tar")' "$tmp/$asset" "$FV_TOOLS"; fi
    elan toolchain link "$TC" "$FV_TOOLS/lean-$LEAN_VERSION-linux"
  fi
fi

mkdir -p "$FV_TOOLS"; cd "$FV_TOOLS"
[ -f package.json ] || npm init -y >/dev/null
npm install --silent --save-exact "@informalsystems/quint@$QUINT_VERSION" "tsx@$TSX_VERSION"
if [ ! -f "tla2tools-$TLA_VERSION.jar" ]; then
  curl -sSfL -o "tla2tools-$TLA_VERSION.jar" "https://github.com/tlaplus/tlaplus/releases/download/v$TLA_VERSION/tla2tools.jar"
fi
echo "$TLA_SHA256  tla2tools-$TLA_VERSION.jar" | sha256sum -c -

echo "== versions"
elan run "$TC" lean --version
"$FV_TOOLS/node_modules/.bin/quint" --version
"$FV_TOOLS/node_modules/.bin/tsx" --version
tlch=$(java -cp "tla2tools-$TLA_VERSION.jar" tlc2.TLC -h 2>&1 || true); echo "$tlch" | grep -m1 Version || true
