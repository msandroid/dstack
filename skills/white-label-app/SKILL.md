---
name: white-label-app
description: >-
  White-label a Gauzy CE (or Slate-style) web app for resale: env branding,
  logos/meta, DEMO=false, scrub user-visible Ever/Gauzy strings/URLs, and write
  ops/licensing docs. Use when the user asks to white-label, rebrand, rename the
  product, prepare a sellable build, or apply Slate-style branding.
---

# White-label app (Gauzy CE / Slate)

## Goal

Ship a **sellable web build** with a custom product identity. Default reference brand from this pack’s origin work:

| Field | Default if user does not specify |
| --- | --- |
| Product name | Slate |
| Company | Slate HQ |
| Site placeholder | `https://slate.local` |
| Theme | Keep existing Cursor Light (`gauzy-light`, accent `#171717`) unless asked |
| Scope | Web only (skip Electron / full-repo URL scrub unless asked) |

Do **not** invent exclusive ownership of AGPL code. Document licensing honestly.

## Workflow checklist

Copy and track:

```
White-label progress:
- [ ] 1. Decide brand fields (name, company, URLs, logos)
- [ ] 2. Update .env + .env.local; run configure; DEMO=false
- [ ] 3. Swap logos / favicon / index.html / manifest
- [ ] 4. Scrub user-visible Ever/Gauzy hardcodes (login → dashboard → settings → about)
- [ ] 5. Fix changelog / What’s New URLs (DB + seed templates)
- [ ] 6. Write docs/<brand>/README.md (ops + licensing)
- [ ] 7. Verify in browser (hard reload)
```

### 1. Brand decisions

Collect or default: `APP_NAME`, company name, logo paths, privacy/TOS/website URLs, `MAIL_FROM_ADDRESS`. Prefer placeholder domain the operator can replace later.

### 2. Environment

Update **both** `.env` and `.env.local` (configure reads `.env`, not only `.env.local`):

- `DEMO=false`
- `APP_NAME` / `APP_SIGNATURE`
- `APP_LOGO` / `PLATFORM_LOGO` / `NO_INTERNET_LOGO`
- `COMPANY_*` links and `COMPANY_NAME`
- `PLATFORM_WEBSITE_URL`, `PLATFORM_PRIVACY_URL`, `PLATFORM_TOS_URL`
- `MAIL_FROM_ADDRESS`

Then run `yarn config:dev` (or project equivalent) and restart UI/API as needed.

Canonical schema often lives in `.scripts/env.ts`; bake path in `.scripts/configure.ts` → `packages/ui-config/.../environment.ts`.

### 3. Assets and meta

- Add wordmark + mark under `apps/gauzy/src/assets/images/logos/`
- Point env logos at those assets
- Set `apps/gauzy/src/index.html` title/author/description and favicon
- Set `apps/gauzy/src/manifest.json` `name` / `short_name` / theme colors

Also replace **fallback** images that still point at `logo_Gauzy.png` (e.g. `gauzy-logo.component.html`).

### 4. Hardcode scrub (user-visible)

Priority surfaces:

- Auth: hide demo blocks via `DEMO=false`; fix magic-login `mailto:` and OAuth “Ever Gauzy” copy
- Header / AI command palette: remove “Ever SI” / upstream product names
- About + Quick Settings FAQ URLs
- Footer is usually env-driven — confirm `COMPANY_*`

Do **not** attempt a repo-wide thousands-of-hits scrub of `gauzy.co` in plugins/legal corpora unless the user expands scope.

See [reference.md](reference.md) for a known leftover checklist.

### 5. Changelog / What’s New

- Update seed templates (`initial-changelog-template.ts`)
- Update live SQLite (or DB) `changelog.learnMoreUrl` rows
- Watch migrations that re-inject `docs.gauzy.co` on refresh
- Hard-reload the login page after API updates (SPA can show stale links)

### 6. Docs for operators / resale

Create `docs/<brand>/README.md` covering:

- Product overview (white-labeled Gauzy CE)
- Start commands (Node version, `yarn start`, SQLite)
- How to change brand (env + logos)
- Accent color / theme notes
- **Licensing**: AGPL-3.0 CE source obligations; no Ever/Gauzy trademarks; closed SaaS/resale needs Ever commercial license (`LICENSES.md`)
- Production checklist: `DEMO=false`, JWT secrets, password change, HTTPS, real domain

### 7. Verify

- Login: no demo credentials panel
- Title, logo, footer = new brand
- Theme still matches requested look
- About / FAQ / What’s New: no upstream marketing hosts on target surfaces
- Spot-check header AI trigger and magic-login mailto after login-adjacent flows

## Out of scope (unless asked)

- Electron / desktop app names and download URLs
- Full legal corpus / i18n dump scrub
- Ever App Switcher catalog removal
- Claiming a proprietary license over AGPL CE

## Additional resources

- Leftover checklist and Gauzy paths: [reference.md](reference.md)
