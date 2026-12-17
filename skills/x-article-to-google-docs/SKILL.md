---
name: x-article-to-google-docs
description: Converts an X (Twitter) Article or long post into a structured Google Doc with headings, lists, source link, and inline images. Use when the user pastes an x.com / twitter.com status or article URL and asks for Google Docs, gdocs, or google-docs conversion.
---

# X Article → Google Docs

Turn an X Article (or long status) into a readable Google Doc. Prefer fidelity to the source over summarization unless the user asks to summarize.

Also follow the attached or available `google-docs` skill for Docs index safety (`find_text`, append `insert_text`, `create_list` anchors, back-to-front positional inserts).

## Workflow

```
Progress:
- [ ] 1. Fetch article text + metadata
- [ ] 2. Collect article images (public URLs)
- [ ] 3. Create blank Google Doc
- [ ] 4. Append structured body
- [ ] 5. Insert images at section anchors (back-to-front)
- [ ] 6. Link source URL; verify; return Doc URL
```

### 1. Fetch content

URL forms: `https://x.com/{user}/status/{id}`, `https://x.com/{user}/article/{id}`, `twitter.com` equivalents.

Try in order until full article body is available:

1. **Browser** (most reliable for X Articles) — open the URL, snapshot or CDP `Runtime.evaluate` for text + images. Expand “Article” / focus mode if the short card is all that loads.
2. **XSearch** — often unavailable; do not block on it.
3. **WebFetch / Context scrape** — `x.com` often 403; try only as fallback (`api.fxtwitter.com/status/{id}` or similar public mirrors).

Capture at minimum:

- Title (Article H1 or first strong headline)
- Author display name + `@handle`
- Date (if shown)
- Full body in reading order (headings, paragraphs, lists, tables-as-text)
- Source URL (canonical status/article link)

Do **not** include reply-thread noise, login walls, or “What’s happening” chrome.

### 2. Collect images

From the loaded article page, collect **article media only**:

- Prefer `img` whose parent link is under `/article/.../media/...`, or cover labeled “Article cover image”.
- Use `https://pbs.twimg.com/media/...` URLs with `?format=png&name=large` (or jpeg) so Google’s Docs fetcher can pull them.
- Skip profile avatars, emoji, UI chrome, and embedded-tweet-only thumbs unless the user asks for those too.
- Record **placement anchors**: which heading or paragraph each image follows in the original (cover → after byline; section figures → after the intro sentence of that section).

`insert_image` requires a **publicly fetchable** HTTP(S) URL (PNG/JPEG/GIF). Auth-walled or data: URLs fail.

### 3. Create the Doc

```
create_document title: "<Article title>"
```

Then append (omit `index` so each call starts a clean paragraph):

| Block | `paragraphStyle` / flags |
|---|---|
| Title | `TITLE` |
| `{Author} (@handle) · {date} · {read time if any}` | `SUBTITLE` + `italic` |
| `Source: {url}` | `SUBTITLE` + `italic`; later `apply_text_style` + `linkUrl` on the URL |
| Section titles | `HEADING_2` |
| Sub-points under a section | `HEADING_3` |
| Body | `NORMAL_TEXT` |
| Enumerations | plain lines → `create_list` (`BULLET_*` or `NUMBERED_*`) |
| Checklists | plain lines → `create_list` `BULLET_CHECKBOX` |

Doc body language: keep the **source language**. UI chrome you add (e.g. the word `Source:`) stays English.

Bold only short high-signal phrases (max a few). Do not restyle the whole doc.

### 4. Insert images

After the text is in place:

1. `find_text` each placement anchor → use `paragraph_end` (or the start of the following paragraph) as `index`.
2. Insert **highest index first** so earlier anchors stay valid.
3. Pass `requiredRevisionId` from the latest read/write; refresh after each insert if a write fails.
4. Set `width` ~450–500 pt for diagrams; keep aspect ratio (omit height or set one side only).

If Google cannot fetch a `pbs.twimg.com` URL, retry once with `name=medium` or the bare `.png` / `.jpg` path. Report any image that still fails; do not block delivering the Doc.

### 5. Finish

- Confirm title, headings, checklist/bullets, source link, and image count.
- Reply with the Doc URL: `https://docs.google.com/document/d/{documentId}/edit`
- One-line note: author/handle + how many images embedded.

## Failure modes

| Symptom | Fix |
|---|---|
| Login wall / empty body | Browser snapshot; scroll; open `/article/` focus link if present |
| Lists merge / wrong numbering | `create_list` with `firstItemText`/`lastItemText`; never guess indexes |
| Image missing in Doc | Public `pbs.twimg.com` URL; back-to-front insert; check Docs fetch errors |
| XSearch / WebFetch fail | Expected — switch to browser immediately |

## Out of scope

- Translating or heavily rewriting unless asked
- Downloading video files (thumbnails only if they are article figures)
- Placing the Doc in a Drive folder unless the user names one (then use Drive move after create)
