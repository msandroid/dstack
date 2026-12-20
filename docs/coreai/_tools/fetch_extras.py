"""Fetchers for the non-DocC Core AI sources. Usage: fetch_extras.py <target> <docs/coreai root>."""

import collections
import html
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

from crawl_docc import fetch, render

APPLE_RELATED = [
    "/documentation/foundationmodels/running-a-core-ai-model-in-a-foundation-models-session",
    "/documentation/evaluations/evaluating-a-core-ai-model",
    "/documentation/evaluations",
    "/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference",
]

TORCH_BASE = "https://apple.github.io/coreai-torch/main"
TORCH_PAGES = [
    "index", "getting-started/installation", "getting-started/quickstart",
    "guides/conversion-workflows", "guides/composite-ops", "guides/custom-op-lowering",
    "guides/custom-metal-kernels", "guides/externalization",
    "coreai-core/index", "coreai-core/tutorials/construct-a-graph",
    "coreai-core/tutorials/run-an-aimodel", "coreai-core/api/coreai",
    "api/TorchConverter", "api/ExternalizeSpec", "api/TorchMetalKernel", "api/debugging",
    "api/supported-aten-ops", "api/composite-ops", "api/generate-composite-decl",
    "faq", "whats-new", "release-notes", "resources",
]

OPT_BASE = "https://apple.github.io/coreai-optimization"
OPT_PAGES = [
    "index", "introduction/installation", "introduction/how_to_use_coreaiopt",
    "introduction/integration_coreai", "introduction/torch_backend", "introduction/checkpoints",
    "quantization/overview", "quantization/basics", "quantization/config", "quantization/advanced",
    "quantization/composite_op_quantization",
    "palettization/overview", "palettization/basics", "palettization/config",
    "pruning/overview", "pruning/basics", "pruning/config",
    "utils/coreai_compression", "utils/joint_compression", "utils/mixed_precision",
    "utils/casting", "utils/activation_comparison",
    "debugging/model_inspection", "debugging/graph_mode_troubleshooting",
    "debugging/palettization_troubleshooting",
    "examples/model_examples/resnet50", "examples/model_examples/edsr",
    "examples/model_examples/mixed_precision_palettization",
    "tutorials/mnist_quantization", "tutorials/mnist_palettization", "tutorials/mnist_pruning",
    "changelog",
]

WWDC26 = {
    "324": "meet-core-ai",
    "326": "integrate-on-device-ai-models-using-core-ai",
    "325": "dive-into-core-ai-model-authoring-and-optimization",
    "330": "optimize-custom-ml-operations-with-metal-tensors",
}


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return r.read().decode()
    except urllib.error.HTTPError:
        return None


def flat(page):
    return page.replace("/", "_")


def apple_index(root):
    fw = root / "apple-developer/framework"
    idx = json.loads((fw / "_index.json").read_text())
    groups = collections.OrderedDict()
    for _path, title, role, name, _depth in idx:
        groups.setdefault(role or "Other", []).append((title, name))
    out = ["# Core AI framework — page index", "",
           "Apple Developer Documentation の Core AI フレームワーク全ページ（記事 + API シンボル）。各ファイル先頭に元 URL を記載。", ""]
    for role, items in groups.items():
        out.append(f"## {role} ({len(items)})\n")
        out += [f"- [{t}]({n})" for t, n in sorted(items)]
        out.append("")
    (fw / "README.md").write_text("\n".join(out))
    (fw / "_index.json").unlink()


def apple_related(root):
    out = root / "apple-developer/related"
    out.mkdir(parents=True, exist_ok=True)
    for path in APPLE_RELATED:
        doc = fetch(path)
        if doc:
            (out / f"{path.rsplit('/', 1)[1]}.md").write_text(render(doc, path)[0])


def notebook_to_md(nb):
    parts = []
    for cell in nb["cells"]:
        src = "".join(cell["source"])
        if cell["cell_type"] == "markdown":
            parts.append(src)
        elif cell["cell_type"] == "code" and src.strip():
            parts.append(f"```python\n{src.rstrip()}\n```")
            text = "".join(
                "".join(o.get("text", "")) or "".join(o.get("data", {}).get("text/plain", ""))
                for o in cell.get("outputs", [])
            ).strip()
            if text:
                parts.append(f"```text\n{text[:1500]}\n```")
    return "\n\n".join(parts) + "\n"


def coreai_torch(root):
    out = root / "coreai-torch"
    out.mkdir(parents=True, exist_ok=True)
    for page in TORCH_PAGES:
        for ext in ("md", "ipynb"):
            body = get(f"{TORCH_BASE}/_sources/{page}.{ext}.txt")
            if body is None:
                continue
            md = notebook_to_md(json.loads(body)) if ext == "ipynb" else body
            (out / f"{flat(page)}.md").write_text(md)
            break
        else:
            print(f"missing coreai-torch page: {page}", file=sys.stderr)


def coreai_optimization(root):
    out = root / "coreai-optimization"
    out.mkdir(parents=True, exist_ok=True)
    for page in OPT_PAGES:
        body = get(f"{OPT_BASE}/{page}.html.md")
        if body is None:
            print(f"missing coreai-optimization page: {page}", file=sys.stderr)
            continue
        (out / f"{flat(page)}.md").write_text(body)


def code_lang(body):
    if "kernel void" in body or "#include <metal" in body:
        return "metal"
    if "let " in body or "func " in body:
        return "swift"
    if re.search(r"^\s*(import (torch|numpy|coreai)|from \w+ import)", body, re.M):
        return "python"
    return "swift"


def wwdc26(root):
    out = root / "wwdc26"
    out.mkdir(parents=True, exist_ok=True)
    for sid, slug in WWDC26.items():
        url = f"https://developer.apple.com/videos/play/wwdc2026/{sid}/"
        page = get(url)
        if page is None:
            print(f"missing WWDC26 session: {sid}", file=sys.stderr)
            continue
        title = html.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S).group(1).strip())
        desc = re.search(r'<meta name="description" content="([^"]*)"', page)
        chapters = list(dict.fromkeys(
            re.findall(r'data-start-time="(\d+)"[^>]*>\s*([^<]+)</a>\s*</li>', page)))
        transcript = re.search(r'id="transcript-content"(.*?)</section>', page, re.S)
        code = re.findall(r"<pre[^>]*><code[^>]*>(.*?)</code></pre>", page, re.S)

        lines = [f"# WWDC26 {sid}: {title}", "", f"<{url}>", ""]
        if desc:
            lines += [html.unescape(desc.group(1)), ""]
        if chapters:
            lines.append("## Chapters\n")
            lines += [f"- {int(s) // 60}:{int(s) % 60:02d} {html.unescape(t.strip())}" for s, t in chapters]
            lines.append("")
        if code:
            lines.append("## Code samples\n")
            for block in code:
                body = html.unescape(re.sub("<[^>]+>", "", block)).strip()
                lines += [f"```{code_lang(body)}", body, "```", ""]
        lines += ["## Transcript", ""]
        if transcript:
            for p in re.findall(r"<p>(.*?)</p>", transcript.group(1), re.S):
                text = " ".join(html.unescape(re.sub("<[^>]+>", "", p)).split())
                if text:
                    lines += [text, ""]
        (out / f"{sid}-{slug}.md").write_text("\n".join(lines) + "\n")


TARGETS = {
    "apple-index": apple_index,
    "apple-related": apple_related,
    "coreai-torch": coreai_torch,
    "coreai-optimization": coreai_optimization,
    "wwdc26": wwdc26,
}

if __name__ == "__main__":
    TARGETS[sys.argv[1]](Path(sys.argv[2]))
