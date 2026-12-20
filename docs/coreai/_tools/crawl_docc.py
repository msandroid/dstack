"""Crawl Apple DocC JSON for a framework and render pages to Markdown."""

import json
import re
import sys
import time
import urllib.request
from pathlib import Path

BASE = "https://developer.apple.com/tutorials/data"
SITE = "https://developer.apple.com"


def fetch(path):
    url = f"{BASE}{path}.json"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if attempt == 2:
                print(f"skip {path}: {e}", file=sys.stderr)
                return None
            time.sleep(1)


def inline(items, refs):
    out = []
    for i in items or []:
        t = i.get("type")
        if t == "text":
            out.append(i["text"])
        elif t == "codeVoice":
            out.append(f"`{i['code']}`")
        elif t in ("emphasis", "newTerm"):
            out.append(f"*{inline(i.get('inlineContent'), refs)}*")
        elif t == "strong":
            out.append(f"**{inline(i.get('inlineContent'), refs)}**")
        elif t == "reference":
            ref = refs.get(i["identifier"], {})
            title = inline(i.get("overridingTitleInlineContent"), refs) or ref.get("title", i["identifier"])
            url = ref.get("url", "")
            if url.startswith("/"):
                url = SITE + url
            out.append(f"[{title}]({url})" if url else title)
        elif t == "link":
            out.append(f"[{i.get('title', i.get('destination'))}]({i.get('destination')})")
        elif t == "image":
            pass
        else:
            out.append(inline(i.get("inlineContent"), refs))
    return "".join(out)


def blocks(items, refs, depth=0):
    out = []
    for b in items or []:
        t = b.get("type")
        if t == "paragraph":
            out.append(inline(b["inlineContent"], refs))
        elif t == "heading":
            out.append("#" * min(b.get("level", 2) + 1, 6) + " " + b["text"])
        elif t == "codeListing":
            out.append(f"```{b.get('syntax') or ''}\n" + "\n".join(b.get("code", [])) + "\n```")
        elif t in ("unorderedList", "orderedList"):
            for n, item in enumerate(b.get("items", []), 1):
                bullet = f"{n}." if t == "orderedList" else "-"
                body = blocks(item.get("content"), refs, depth + 1).replace("\n", "\n   ")
                out.append(f"{bullet} {body}")
        elif t == "aside":
            body = blocks(b.get("content"), refs, depth + 1)
            name = b.get("name") or b.get("style", "Note").title()
            out.append("\n".join(f"> {l}" if l else ">" for l in f"**{name}:** {body}".split("\n")))
        elif t == "table":
            rows = b.get("rows", [])
            if rows:
                cells = [[blocks(c, refs).replace("\n", " ") for c in r] for r in rows]
                out.append("| " + " | ".join(cells[0]) + " |")
                out.append("|" + "---|" * len(cells[0]))
                out.extend("| " + " | ".join(r) + " |" for r in cells[1:])
        elif t == "termList":
            for it in b.get("items", []):
                out.append(f"- **{inline(it['term']['inlineContent'], refs)}**: "
                           + blocks(it["definition"]["content"], refs).replace("\n", " "))
        elif t == "links":
            for ident in b.get("items", []):
                ref = refs.get(ident, {})
                out.append(f"- [{ref.get('title')}]({SITE}{ref.get('url', '')})")
    return "\n\n".join(x for x in out if x)


def render(doc, path):
    refs = doc.get("references", {})
    md = doc.get("metadata", {})
    lines = [f"# {md.get('title', path)}", ""]
    role = md.get("roleHeading")
    if role:
        lines.append(f"*{role}* — <{SITE}{path}>")
        lines.append("")
    abstract = inline(doc.get("abstract"), refs)
    if abstract:
        lines += [abstract, ""]
    for sec in doc.get("primaryContentSections", []):
        kind = sec.get("kind")
        if kind == "declarations":
            for d in sec.get("declarations", []):
                code = "".join(tok.get("text", "") for tok in d.get("tokens", []))
                lines += ["```swift", code, "```", ""]
        elif kind == "content":
            lines += [blocks(sec.get("content"), refs), ""]
        elif kind == "parameters":
            lines.append("## Parameters\n")
            for p in sec.get("parameters", []):
                lines.append(f"- `{p['name']}`: " + blocks(p.get("content"), refs).replace("\n", " "))
            lines.append("")
        elif kind == "properties":
            lines.append(f"## {sec.get('title', 'Properties')}\n")
            for p in sec.get("items", []):
                lines.append(f"- `{p['name']}`: " + blocks(p.get("content"), refs).replace("\n", " "))
            lines.append("")
    children = []
    for key in ("topicSections", "relationshipsSections", "seeAlsoSections"):
        for sec in doc.get(key, []):
            title = sec.get("title", key)
            ids = sec.get("identifiers", [])
            if not ids:
                continue
            lines.append(f"## {title}\n")
            for ident in ids:
                ref = refs.get(ident, {})
                url = ref.get("url", "")
                summary = inline(ref.get("abstract"), refs)
                lines.append(f"- [{ref.get('title', ident)}]({SITE}{url})" + (f" — {summary}" if summary else ""))
                if key == "topicSections" and url.startswith("/documentation/"):
                    children.append(url)
            lines.append("")
    return "\n".join(lines).rstrip() + "\n", children


def slug(path, root):
    rel = path[len(root):].strip("/") or "index"
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", rel.replace("/", "__"))


def main(root, out_dir, max_depth):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    seen, queue, index = set(), [(root, 0)], []
    while queue:
        path, depth = queue.pop(0)
        if path in seen:
            continue
        seen.add(path)
        doc = fetch(path)
        if not doc:
            continue
        text, children = render(doc, path)
        name = slug(path, root) + ".md"
        (out / name).write_text(text)
        index.append((path, doc.get("metadata", {}).get("title", path),
                      doc.get("metadata", {}).get("roleHeading", ""), name, depth))
        if depth < max_depth:
            queue += [(c, depth + 1) for c in children if c.startswith(root)]
    (out / "_index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
    print(f"{len(index)} pages -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
