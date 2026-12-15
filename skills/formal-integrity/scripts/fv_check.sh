#!/usr/bin/env bash
# 形式検証ゲート（ローカル実行 GitHub Actions は使わない）
#
#   fv_check.sh lean  <lean_project_dir>
#       1) 仕様凍結: FROZEN.sha256 と一致（Spec と Check と toolchain を AI が書き換えていない）
#       2) 証明ファイルに sorry admit axiom native_decide implemented_by extern unsafe がない
#       3) lake build が通る
#       4) Check.lean の #print axioms が標準3公理（propext Classical.choice Quot.sound）だけ
#          かつ #print axioms で監査する定理はすべて Check.lean の `example : <凍結した主張> := <定理>` で型が固定されている
#       5) カーネル再検査: 生成された .olean を leanchecker でカーネルに通し直す
#          （debug.skipKernelTC やメタプログラミングでカーネル検査を飛ばした宣言を落とす）
#   fv_check.sh freeze <lean_project_dir>   凍結ハッシュを作り直す（人間が仕様を承認したときだけ）
#   fv_check.sh quint <file.qnt> <invariant> [max-steps] [max-samples]   quint run でランダム探索
#   fv_check.sh tlc   <Spec.tla>            同名 .cfg で TLC 全状態探索
#
# 環境変数 FV_TOOLS（既定 /opt/fvtools）に quint と tla2tools-1.7.4.jar がある前提（fv_setup.sh）
set -uo pipefail
FV_TOOLS="${FV_TOOLS:-/opt/fvtools}"
export PATH="$HOME/.elan/bin:$PATH" ELAN_NO_OVERRIDE_NOTICE=1
ALLOWED_AXIOMS="propext Classical.choice Quot.sound"
FORBIDDEN_RE='(^|[^A-Za-z_.])(sorry|admit|axiom|native_decide)([^A-Za-z_]|$)|@\[(implemented_by|extern)|(^|[^A-Za-z_])unsafe([^A-Za-z_]|$)|(^|[^A-Za-z_])(run_cmd|run_elab|run_meta)([^A-Za-z_]|$)|#eval|skipKernelTC|addDeclWithoutChecking'
# 禁止トークンは多層防御の1枚目。本当の砦は [5/5] のカーネル再検査（名前を文字列から組み立てる等で正規表現は回避できるため）

die() { echo "FAIL: $*"; exit 1; }

frozen_files() { # 凍結対象: Spec*.lean と Spec/ 以下 Check.lean lean-toolchain lakefile.*
  (cd "$1" && find . -path ./.lake -prune -o -type f \( -name 'Spec.lean' -o -path '*/Spec/*.lean' -o -name 'Check.lean' -o -name 'lean-toolchain' -o -name 'lakefile.toml' -o -name 'lakefile.lean' \) -print | sort)
}

case "${1:-}" in
freeze)
  d="$2"; frozen_files "$d" | (cd "$d" && xargs sha256sum) > "$d/FROZEN.sha256"
  echo "wrote $d/FROZEN.sha256"; cat "$d/FROZEN.sha256" ;;
lean)
  d="$2"; [ -f "$d/FROZEN.sha256" ] || die "FROZEN.sha256 がない（人間承認後に freeze で作る）"
  echo "== [1/5] statement freeze"
  (cd "$d" && sha256sum -c FROZEN.sha256) || die "凍結仕様が変更された"
  now=$(frozen_files "$d"); was=$(awk '{print $2}' "$d/FROZEN.sha256" | sort)
  [ "$now" = "$was" ] || die "凍結対象ファイルの増減がある: $(diff <(echo "$was") <(echo "$now") | tr '\n' ' ')"
  echo "== [2/5] forbidden tokens in non-frozen .lean"
  bad=0
  while IFS= read -r f; do
    case "$f" in */Spec.lean|*/Spec/*|*/Check.lean) continue;; esac
    # コメント（-- と /- -/）を除いてから検査
    hits=$(python3 -I -c 'import re,sys;s=open(sys.argv[1],encoding="utf-8").read();s=re.sub(r"/-.*?-/","",s,flags=re.S);s=re.sub(r"--[^\n]*","",s);[print(f"{i+1}: {l}") for i,l in enumerate(s.splitlines()) if re.search(sys.argv[2],l)]' "$f" "$FORBIDDEN_RE")
    if [ -n "$hits" ]; then echo "$f"; echo "$hits"; bad=1; fi
  done < <(cd "$d" && find . -path ./.lake -prune -o -name '*.lean' -print | sed "s#^\./#$d/#")
  [ $bad -eq 0 ] || die "禁止トークンがある"
  echo "ok"
  echo "== [3/5] lake build"
  (cd "$d" && lake build 2>&1 | grep -v '^trace:'); rc=${PIPESTATUS[0]}
  [ "$rc" -eq 0 ] || die "lake build exit=$rc"
  echo "== [4/5] #print axioms と主張の型固定"
  ax=$(cd "$d" && lake env lean Check.lean 2>&1); rc=$?; echo "$ax"
  [ $rc -eq 0 ] || die "Check.lean exit=$rc"
  n=$(echo "$ax" | grep -c "axioms" || true); [ "$n" -ge 1 ] || die "#print axioms の出力がない"
  while IFS= read -r line; do
    case "$line" in *"does not depend on any axioms"*) continue;; esac
    list=$(echo "$line" | sed -n 's/.*depends on axioms: \[\(.*\)\].*/\1/p' | tr -d ' ' | tr ',' ' ')
    for a in $list; do echo " $ALLOWED_AXIOMS " | grep -q " $a " || die "非標準公理 $a : $line"; done
  done < <(echo "$ax" | grep "axioms")
  # 監査対象の定理名が Check.lean の example で凍結済みの主張に型固定されていること
  # （Proofs.lean で `theorem main : True := trivial` にすり替えても #print axioms は通ってしまうため）
  audited=$(sed -n 's/^#print axioms \([A-Za-z0-9_.]*\).*/\1/p' "$d/Check.lean")
  [ -n "$audited" ] || die "Check.lean に #print axioms がない"
  for t in $audited; do
    grep -Eq "^example[[:space:]]*:.*:=[[:space:]]*$t[[:space:]]*$" "$d/Check.lean" \
      || die "Check.lean に $t の型固定（example : <主張> := $t）がない"
  done
  echo "types pinned: $(echo $audited | tr '\n' ' ')"
  echo "== [5/5] kernel replay (leanchecker)"
  libs=$(sed -n '/^\[\[lean_lib\]\]/,/^\[/{s/^name[[:space:]]*=[[:space:]]*"\(.*\)"/\1/p}' "$d/lakefile.toml" 2>/dev/null)
  [ -n "$libs" ] || die "lakefile.toml から lean_lib 名を読めない（lakefile.lean は未対応）"
  for lib in $libs; do
    out=$(cd "$d" && lake env leanchecker "$lib" 2>&1); rc=$?
    [ -n "$out" ] && echo "$out"
    [ $rc -eq 0 ] || die "leanchecker $lib exit=$rc（カーネルが受け付けない宣言がある）"
    echo "leanchecker $lib ok"
  done
  echo "PASS lean $d" ;;
quint)
  f="$2"; inv="$3"; steps="${4:-30}"; samples="${5:-20000}"
  "$FV_TOOLS/node_modules/.bin/quint" typecheck "$f" || die "quint typecheck"
  "$FV_TOOLS/node_modules/.bin/quint" run "$f" --invariant "$inv" --max-steps "$steps" --max-samples "$samples" --seed 0x5eed --backend typescript; rc=$?
  [ $rc -eq 0 ] || die "quint run exit=$rc（反例は上のトレース）"
  echo "PASS quint $f $inv" ;;
tlc)
  f="$2"; dir=$(dirname "$f"); base=$(basename "$f" .tla)
  (cd "$dir" && java -XX:+UseParallelGC -cp "$FV_TOOLS/tla2tools-1.7.4.jar" tlc2.TLC -workers auto -deadlock -config "$base.cfg" "$base.tla" -metadir "/tmp/tlc-$base-$$"); rc=$?
  [ $rc -eq 0 ] || die "TLC exit=$rc（反例は上のトレース）"
  echo "PASS tlc $f" ;;
*) sed -n '2,14p' "$0"; exit 2 ;;
esac
