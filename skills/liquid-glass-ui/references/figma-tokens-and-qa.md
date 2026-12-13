# Figma Optical Tokens, Performance Budgets & QA Matrix

Design-time tokens and release gates for Liquid Glass–aligned UI. Figma previews approximate runtime optics; web implementation still requires displacement maps and engine-specific fallbacks (see web cross-platform reference).

---

## 1. Figma two-frame rule

Build every glass control as **two frames**:

| Layer | Role |
|-------|------|
| **Underlayer** | **Fill + Shadow** — base tint and outer elevation |
| **Glass Effect frame** | **0% fill opacity** on the frame itself; apply Figma **Glass Effect** with **Linear Burn** dark inner shadow + **Linear Dodge** specular inner shadow |

### Constraints (do not violate)

- **No 100% opaque fill** on the Glass Effect frame (destroys parallax read).
- **No Background Blur alongside Glass** — use **Frost** / radius inside the Glass effect instead.
- **One glass layer per place** — no Glass-on-Glass stacking in mockups.
- Figma **does not export `feDisplacementMap`** — pair mocks with the web reference and:

  ```bash
  python3 scripts/generate_displacement_map.py --width W --height H --radius R --bezel B --format svg
  ```

---

## 2. Parameter presets (Apple iOS / iPadOS 27 UI kit analysis, ~1268 layers)

| Use case | Frost | Depth | Refraction | Light | Dispersion | Splay | Notes |
|----------|-------|-------|------------|-------|------------|-------|-------|
| **Standard controls** | 6 | 30 | 0.70 | 0.25 | 0.20 | 0.20 | ~**73%** of kit layers |
| **Large surfaces** | 16 | 30 | 0.70 | 0.25 | 0.20 | 0.20 | Same ratios, higher frost |
| **Clear variant** | 0–4 | 30 | 0.70 | **0.40** | 0.20 | 0.20 | Dark scrim **~35%** on bright media |
| **Transient knobs** | **0** | **7** | **0.80** | 0.25–0.35 | 0.20 | 0.20 | Short-lived controls |
| **Custom Web / shader safe** | 10–25 | **≤ 20** | 0.50–0.70 | 0.20–0.30 | **≤ 0.15** | 0.20 | Safer for SVG / GPU implementations |

### Required Figma variable modes

Configure modes so exports and handoff cover accessibility and tint extremes:

- **Light** / **Dark** / **Increased Contrast**
- **Reduced Transparency**
- **Tint Ultra Clear**
- **Tint Fully Tinted**

---

## 3. Performance budgets

| Budget | Limit |
|--------|--------|
| Glass layers per screen | **≤ 4** |
| Blur radius | Mobile **≤ 40px**; tablet / desktop **≤ 60px** |
| Specular amplitude (inner highlight) | **≤ 6px** |
| Text contrast | **≥ 4.5 : 1** |
| Icon contrast | **≥ 3.0 : 1** |

---

## 4. Pre-release QA checklist

Test on **real devices**, not simulator-only.

### Visual / layering

- [ ] Glass **layer boundaries** — no accidental double glass or clipped rim
- [ ] **Appearance modes:** Light, Dark, Increased Contrast
- [ ] OS **transparency** settings: Reduce Transparency ON/OFF

### Accessibility (a11y 4-pack)

- [ ] **VoiceOver / TalkBack** focus order on controls above glass
- [ ] **Dynamic Type** / largest content sizes — no clipped labels
- [ ] **Reduce Transparency** — opaque or scrim fallback readable
- [ ] **Reduce Motion** — no required motion for glass legibility

### Stress scenarios

- [ ] **Worst scroll backgrounds** — **text-on-text** behind glass (contrast collapse)
- [ ] **Desktop inactive window** — chrome still legible when unfocused

### Web

- [ ] **Three engines:** Chromium, WebKit (Safari), Firefox — verify `filter: url(#refract)` path and fallback CSS
- [ ] Confirm Safari does not rely on discarded `backdrop-filter` + `url()` mixes

---

## Quick matrix: design → engineering handoff

| Figma artifact | Engineering deliverable |
|----------------|-------------------------|
| Glass frame + underlayer | Component tokens (frost, depth, refraction, light, dispersion, splay) |
| 0% fill glass frame | No opaque glass plane in CSS/native |
| Frost-only (no duplicate BG blur) | Single blur budget per layer |
| Variable modes | Theme + Reduced Transparency + tint extremes in code |
| No exported displacement | `generate_displacement_map.py` + SVG `filter` id |