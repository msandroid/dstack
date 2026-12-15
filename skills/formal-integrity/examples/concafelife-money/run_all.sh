#!/usr/bin/env bash
# ConcafeLife 所持金不変条件の検証一式（証明 + ゲート + 実コードブリッジ + 棚卸し + ミューテーション）
#   CONCAFE_ROOT=/path/to/ConcafeLife ./run_all.sh
# 生ログは evidence/ に保存する
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd); K=$(cd "$here/../.." && pwd)
: "${CONCAFE_ROOT:?CONCAFE_ROOT に ConcafeLife のチェックアウトを指定}"
export FV_TOOLS="${FV_TOOLS:-/opt/fvtools}" EXAMPLE_DIR="$here" PATH="$HOME/.elan/bin:$PATH"
ev="$here/evidence"; mkdir -p "$ev"; rc=0
{ echo "concafelife commit: $(git -C "$CONCAFE_ROOT" rev-parse HEAD 2>/dev/null)"; echo "dstack commit: $(git -C "$K" rev-parse HEAD 2>/dev/null)"; lean --version 2>/dev/null; date -u +%FT%TZ; } > "$ev/meta.txt"
run() { local name=$1; shift; "$@" > "$ev/$name.log" 2>&1; local r=$?; echo "$name exit=$r" | tee -a "$ev/summary.txt"; [ $r -eq 0 ] || rc=1; }
: > "$ev/summary.txt"
run proof        "$K/scripts/fv_check.sh" lean "$here/lean"
run bridge       env CONCAFE_ROOT="$CONCAFE_ROOT" "$FV_TOOLS/node_modules/.bin/tsx" "$here/bridge/money_bridge.mts" 300 200
run census       python3 -I "$here/census/money_census.py" "$CONCAFE_ROOT" "$here/census/census.json"
run mutate_lean  python3 -I "$K/scripts/fv_mutate.py" "$here/mutations/lean.json"   --example-dir "$here"
run mutate_gate  python3 -I "$K/scripts/fv_mutate.py" "$here/mutations/gate.json"   --example-dir "$here"
run mutate_bridge env CONCAFE_ROOT="$CONCAFE_ROOT" python3 -I "$K/scripts/fv_mutate.py" "$here/mutations/bridge.json" --example-dir "$here"
run mutate_census env CONCAFE_ROOT="$CONCAFE_ROOT" python3 -I "$K/scripts/fv_mutate.py" "$here/mutations/census.json" --example-dir "$here"
echo "overall exit=$rc" | tee -a "$ev/summary.txt"; exit $rc
