#!/usr/bin/env python3
"""負の対照実験（ミューテーション検証）。

各ミューテーションを作業コピーに当てて verify コマンドを実行し
「失敗する（KILLED）」ことを確かめる。1つでも通過（SURVIVED）したら exit 1。
仕様が空虚（ザル）でないこと 検査が実コードの欠陥を捕まえることの証拠になる。

使い方:
  python3 -I fv_mutate.py <mutations.json> --example-dir <dir> [--log <file>]
mutations.json の workdir は example-dir からの相対パスか $ENV 展開。
verify 内の {dir} は作業コピーのパスに置換される。
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, time

ap = argparse.ArgumentParser()
ap.add_argument("spec")
ap.add_argument("--example-dir", required=True)
ap.add_argument("--log")
a = ap.parse_args()

spec = json.load(open(a.spec, encoding="utf-8"))
ex = os.path.abspath(a.example_dir)
os.environ.setdefault("EXAMPLE_DIR", ex)
wd = os.path.expandvars(spec["workdir"])
src = wd if os.path.isabs(wd) else os.path.join(ex, wd)
if not os.path.isdir(src):
    print(f"workdir がない: {src}"); sys.exit(2)

out = open(a.log, "w", encoding="utf-8") if a.log else None
def log(m):
    print(m, flush=True)
    if out: out.write(m + "\n"); out.flush()

# 重い生成物と素材は写さない（unreal はソースとマスターデータ JSON を検査対象にするので丸ごとは外さない）
ignore = shutil.ignore_patterns(".git", "node_modules", "dist", "public", "e2e",
                               "Binaries", "Intermediate", "Saved", "DerivedDataCache",
                               "*.uasset", "*.umap", "*.mp4", "*.webm", "*.png", "*.jpg", "*.jpeg", "*.wav", "*.ogg")
results = []
for m in spec["mutations"]:
    tmp = tempfile.mkdtemp(prefix="fvmut-")
    dst = os.path.join(tmp, "w")
    # .lake は再利用してビルドを速くする（olean は入力ハッシュで無効化される）
    shutil.copytree(src, dst, ignore=ignore, symlinks=True)
    p = os.path.join(dst, m["file"])
    text = open(p, encoding="utf-8").read()
    # 1 ミューテーション = 1 ファイルへの置換 1 つ以上（"edits": [{"old","new"},...] で複数可）
    edits = m.get("edits") or [{"old": m["old"], "new": m["new"]}]
    bad = None
    for e in edits:
        n = text.count(e["old"])
        if n != 1:
            bad = n; break
        text = text.replace(e["old"], e["new"])
    if bad is not None:
        log(f"[{m['id']}] ERROR old が {bad} 箇所（1 箇所であること）"); results.append((m["id"], "ERROR")); shutil.rmtree(tmp); continue
    open(p, "w", encoding="utf-8").write(text)
    cmd = os.path.expandvars(spec["verify"].replace("{dir}", dst))
    t = time.time()
    r = subprocess.run(cmd, shell=True, cwd=dst, capture_output=True, text=True)
    tail = "\n".join((r.stdout + r.stderr).strip().splitlines()[-6:])
    verdict = "KILLED" if r.returncode != 0 else "SURVIVED"
    log(f"[{m['id']}] {verdict} exit={r.returncode} {time.time()-t:.1f}s  ({m['why']})")
    for line in tail.splitlines(): log(f"    | {line}")
    results.append((m["id"], verdict))
    shutil.rmtree(tmp)

killed = sum(1 for _, v in results if v == "KILLED")
# ERROR（置換先が見つからない）は検出扱いにしない
log(f"[summary] {spec['description']}: killed={killed}/{len(results)}")
sys.exit(0 if killed == len(results) else 1)
