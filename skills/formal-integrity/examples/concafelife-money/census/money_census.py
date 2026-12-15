#!/usr/bin/env python3
"""所持金を書き換える箇所の棚卸し（証明と実装のずれ検出）。

Lean モデルは engine.ts / ConcafeRules.cpp の所持金を動かす関数を 5 種類の Action に抽象化している。
新しく所持金を動かす関数が増えたり 既存の関数で書き換え箇所が増減したりすると
抽象（README の対応表）とブリッジの操作一覧が古くなるので 機械的に止める。

  python3 -I money_census.py <ConcafeLife ルート> <census.json>
終了コード: 0=一致 1=ずれあり 2=実行エラー
ずれが出たら: 1) 新しい書き換えが Lean の Action のどれに当たるか決める（当たらなければ仕様の見直し＝人間承認）
2) README の対応表とブリッジの操作一覧を直す 3) census.json を更新する
"""
import json, re, sys
from collections import Counter

root, spec_path = sys.argv[1], sys.argv[2]
spec = json.load(open(spec_path, encoding="utf-8"))

def ts_sites(path):
    fn, out = None, Counter()
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\s*(?:export\s+)?(?:async\s+)?function\s+(\w+)", line)
        if m: fn = m.group(1)
        if re.match(r"\s*money\s*:", line):  # GameState を作るオブジェクトリテラルの money プロパティ
            out[fn] += 1
    return out

SIG = re.compile(r"^\t(?:static\s+)?(?:const\s+)?[A-Za-z_][\w:<>,\s\*&]*?\s+\**&?([A-Za-z_]\w*)\s*\(")
def cpp_sites(path):
    fn, out = None, Counter()
    for line in open(path, encoding="utf-8-sig"):
        m = SIG.match(line)
        if m and not line.rstrip().endswith(";") and not re.match(r"^\t(return|if|else|for|while)\b", line):
            fn = m.group(1)
        if re.search(r"\.Money\s*(\+=|-=|=(?!=))|\bNextMoney\s*-=", line):
            out[fn] += 1
    return out

rc = 0
for entry in spec["files"]:
    path = f"{root}/{entry['path']}"
    try:
        got = (ts_sites if entry["kind"] == "ts" else cpp_sites)(path)
    except OSError as e:
        print(f"ERROR {e}"); sys.exit(2)
    want = {k: v["sites"] for k, v in entry["functions"].items()}
    print(f"== {entry['path']}  sites={sum(got.values())} functions={len(got)}")
    for fn in sorted(set(got) | set(want)):
        g, w = got.get(fn, 0), want.get(fn, 0)
        tag = "ok" if g == w else "DRIFT"
        if g != w: rc = 1
        action = entry["functions"].get(fn, {}).get("action", "未対応（Lean の Action に未割り当て）")
        print(f"  [{tag}] {fn}: sites={g} expected={w} -> {action}")
print("PASS census" if rc == 0 else "FAIL census: 所持金を書き換える箇所が対応表とずれている（README の手順で更新）")
sys.exit(rc)
