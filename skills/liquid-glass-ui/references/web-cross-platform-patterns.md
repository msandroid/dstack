# Web & Cross-Platform Liquid Glass Patterns

This reference describes how to implement Liquid Glass–style optics on the web and in cross-platform shells, in an order that preserves accessibility, App Store review safety, and cross-browser behavior.

---

## 1. Web UI architecture selection rules

### What standard CSS cannot do

- **Optical refraction** (bending light through a curved glass volume per Snell’s law) cannot be drawn with standard CSS alone.
- The private WebKit property `-apple-visual-effect: -apple-system-glass-material` is **not** usable on the general web or in App Store–reviewed apps that must not rely on undocumented platform APIs.

### Selection order (apply in sequence until requirements are met)

#### 1) Full-browser real refraction (Chrome, Safari, Firefox — default path)

- Model **Snell’s law** for air → glass: index **1.0 → 1.5**.
- Build **R/G displacement maps** and feed them into SVG **`feDisplacementMap`**.
- Apply CSS **`filter: url(#refract)`** to a **decorative / synced background clone layer** (the layer that shows refracted content behind the glass shape).
- Keep **buttons, inputs, and primary text** on an **unfiltered front layer** so text selection, keyboard focus, and screen readers behave normally.
- Generate maps with:

  ```bash
  python3 scripts/generate_displacement_map.py --width W --height H --radius R --bezel B --format svg
  ```

- **Packages** (pin versions in production):
  - **`@samasante/liquid-glass`** — React 18+; WebGL fallback for video/canvas-backed content.
  - **liquidglass.dev** — zero-dependency Web Components.
- **Blur budgets:** mobile **≤ 40px**; desktop **≤ 60px**.

#### 2) WebGL2 / WebGPU shader

- Use **only** for **hero** surfaces or **live video overlays**.
- **Not** for general DOM buttons, forms, or app chrome — Safari SVG limits and DOM integration costs make this a poor default.

#### 3) CSS pseudo-glass + accessibility fallback

- Baseline when refraction is unsupported or user settings demand simplicity.
- Honor **`prefers-reduced-transparency: reduce`** with opaque or high-scrim surfaces.

### Safari / WebKit trap: mixed `url(#svgFilter)` and `blur()`

WebKit **discards the entire `backdrop-filter` declaration** if `url(#svgFilter)` is mixed with `blur()` in the same rule.

**Cross-browser rule:**

- Use normal **`filter: url()`** on the cloned background layer — **not** `backdrop-filter: url()`.

**Chromium-only progressive enhancement** (if you intentionally add `backdrop-filter: url()`):

1. Always declare plain fallback **first**:

   ```css
   backdrop-filter: blur(12px) saturate(160%);
   -webkit-backdrop-filter: blur(12px) saturate(160%);
   ```

2. Override **only** with an SSR-safe Chromium-only class after feature detection.

### SVG filter implementation notes

- **`primitiveUnits="userSpaceOnUse"`** — map coordinates match layout pixels.
- **`feFuncA`** — keep **alpha = 1** fixed where spec requires stable compositing.
- Scale displacement and blur radii by **`devicePixelRatio`** for crisp edges on Retina displays.

---

## 2. Three-layer Web Liquid Glass component template

Structure: **optics** (refraction + frost) → **rim** (specular / inner shadow) → **content** (typography and controls, never filtered).

### HTML structure (toolbar example)

```html
<div
  class="liquid-glass"
  role="toolbar"
  aria-label="Primary actions"
>
  <div class="liquid-glass__layer liquid-glass__layer--optics" aria-hidden="true"></div>
  <div class="liquid-glass__layer liquid-glass__layer--rim" aria-hidden="true"></div>
  <div class="liquid-glass__layer liquid-glass__layer--content">
    <button type="button" aria-label="Compose">…</button>
    <button type="button" aria-label="Search">…</button>
  </div>
</div>

<svg class="liquid-glass__defs" aria-hidden="true">
  <filter id="refract" primitiveUnits="userSpaceOnUse" x="0" y="0" width="100%" height="100%">
    <!-- feImage displacement maps + feDisplacementMap; generated via generate_displacement_map.py -->
  </filter>
</svg>
```

Place the **synced background clone** as a sibling (or pseudo-element stack) that receives `filter: url(#refract)`; keep the toolbar’s interactive children in `.liquid-glass__layer--content` without that filter.

### CSS (pill pattern with tokens and fallbacks)

```css
.liquid-glass {
  --lg-fill-light: rgba(255, 255, 255, 0.12);
  --lg-fill-dark: rgba(30, 30, 30, 0.35);
  --lg-rim-specular: rgba(255, 255, 255, 0.45);
  --lg-rim-burn: rgba(0, 0, 0, 0.25);
  --lg-blur: 24px;
  --lg-saturate: 160%;
  position: relative;
  display: inline-flex;
  border-radius: 999px;
  isolation: isolate;
}

@media (max-width: 768px) {
  .liquid-glass {
    --lg-blur: min(var(--lg-blur), 40px);
  }
}

@media (min-width: 769px) {
  .liquid-glass {
    --lg-blur: min(var(--lg-blur), 60px);
  }
}

@media (prefers-color-scheme: dark) {
  .liquid-glass {
    --lg-surface: var(--lg-fill-dark);
  }
}

@media (prefers-color-scheme: light) {
  .liquid-glass {
    --lg-surface: var(--lg-fill-light);
  }
}

@media (prefers-reduced-transparency: reduce) {
  .liquid-glass {
    --lg-surface: Canvas;
    --lg-blur: 0px;
  }
  .liquid-glass__layer--optics {
    filter: none !important;
  }
}

@media (prefers-reduced-motion: reduce) {
  .liquid-glass,
  .liquid-glass__layer--optics {
    transition: none;
  }
}

.liquid-glass__layer {
  position: absolute;
  inset: 0;
  border-radius: inherit;
  pointer-events: none;
}

.liquid-glass__layer--optics {
  background: var(--lg-surface);
  backdrop-filter: blur(var(--lg-blur)) saturate(var(--lg-saturate));
  -webkit-backdrop-filter: blur(var(--lg-blur)) saturate(var(--lg-saturate));
  /* Applied on separate clone layer in production: filter: url(#refract); */
}

.liquid-glass__layer--rim {
  box-shadow:
    inset 0 1px 0 var(--lg-rim-specular),
    inset 0 -1px 2px var(--lg-rim-burn);
}

.liquid-glass__layer--content {
  position: relative;
  display: flex;
  gap: 0.25rem;
  align-items: center;
  padding: 0.5rem 0.75rem;
  pointer-events: auto;
}
```

---

## 3. React Native / Expo

### Platform reality

- **JavaScript `View` tab bars do not receive OS Liquid Glass.** Use **`expo-router` / `native-tabs`** plus **`expo-glass-effect`** with runtime guards and **Reduce Transparency** handling.

### TypeScript sample

```tsx
import { AccessibilityInfo, Platform, View, Text, StyleSheet } from 'react-native';
import {
  GlassContainer,
  GlassView,
  isGlassEffectAPIAvailable,
} from 'expo-glass-effect';
import { useEffect, useState } from 'react';

export function GlassPillToolbar() {
  const [reduceTransparency, setReduceTransparency] = useState(false);
  const glassAvailable = Platform.OS === 'ios' && isGlassEffectAPIAvailable();

  useEffect(() => {
    const sub = AccessibilityInfo.addEventListener(
      'reduceTransparencyChanged',
      setReduceTransparency
    );
    AccessibilityInfo.isReduceTransparencyEnabled().then(setReduceTransparency);
    return () => sub.remove();
  }, []);

  const useGlass = glassAvailable && !reduceTransparency;

  if (!useGlass) {
    return (
      <View style={styles.fallbackPill} accessibilityRole="toolbar">
        <Text style={{ color: PlatformColor('labelColor') }}>Actions</Text>
      </View>
    );
  }

  return (
    <GlassContainer style={styles.pill} accessibilityRole="toolbar">
      <GlassView style={StyleSheet.absoluteFill} />
      <Text style={{ color: PlatformColor('labelColor') }}>Actions</Text>
    </GlassContainer>
  );
}

const styles = StyleSheet.create({
  pill: { borderRadius: 999, paddingHorizontal: 16, paddingVertical: 10 },
  fallbackPill: {
    borderRadius: 999,
    paddingHorizontal: 16,
    paddingVertical: 10,
    backgroundColor: 'rgba(240,240,240,0.95)',
  },
});
```

### `@callstack/liquid-glass` interactive prop

The **`interactive`** prop may require a **remount** when toggling. Use **`key={String(isInteractive)}`** on the glass component so native state resets correctly.

---

## 4. Tauri / Electron

### Tauri (macOS 26+)

- Prefer **native `NSGlassEffectView`** via **liquid-glass-rs** or **tauri-plugin-liquid-glass-api**.
- Gate with **`cfg(target_os = "macos")`** and an **OS version check** at runtime.
- **Windows:** Mica / Acrylic where available.
- **Linux:** opaque fallback.
- **WebView:** `html` / `body` **transparent**; **opaque** surfaces on **content panes**; glass **only on window chrome** (title bar, toolbars), not on readable document areas.

### Electron

- Libraries such as **electron-liquid-glass** require **Electron 30+** on a **current minor** release line.
- Do **not** ship **`unstable_` private APIs** in production builds.

---

## 5. Flutter architecture choice (pick one; minimize mixing)

| Strategy | When to use | Fallback |
|----------|-------------|----------|
| **iOS / macOS native UX** | Apple-first product | **`cupertino_native_better`** via **platform views**; on older or non-Apple OS use **Cupertino** / **Material** without native glass |
| **Cross-OS unified + WCAG** | Single design system across platforms | **Impeller SDF refraction** (or **`cupertino_ui`** package) with **fixed blur / scrim design tokens** |

Mixing native platform views and custom shader glass in the same screen increases jank and inconsistent tint behavior — choose one primary path per app shell.