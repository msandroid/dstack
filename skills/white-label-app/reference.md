# White-label reference (Gauzy CE)

## Key paths

| Concern | Path |
| --- | --- |
| Env schema | `.scripts/env.ts` |
| Configure / bake | `.scripts/configure.ts` → `packages/ui-config/src/lib/environments/environment*.ts` |
| Web index / PWA | `apps/gauzy/src/index.html`, `apps/gauzy/src/manifest.json` |
| Logos | `apps/gauzy/src/assets/images/logos/` |
| Logo component + fallback | `packages/ui-core/theme/src/lib/components/gauzy-logo/` |
| Header / AI palette | `packages/ui-core/theme/.../header/`, `.../ai-command-palette/` |
| Theme settings FAQ | `packages/ui-core/theme/.../theme-settings/` |
| About | `apps/gauzy/src/app/pages/about/` |
| Auth / What’s New | `packages/ui-auth/` |
| Changelog seed | `packages/plugins/changelog/src/lib/initial-changelog-template.ts` |
| Changelog migration risk | `packages/core/.../migrations/*RefreshChangelogContent*` |
| Local SQLite | `apps/api/data/gauzy.sqlite3` |
| Operator docs example | `docs/slate/README.md` |

## Known leftovers to re-check

User-visible (fix when white-labeling):

- [ ] Header / command palette: “Ask Ever SI…”
- [ ] Magic login: `mailto:forgot@gauzy.co`
- [ ] OAuth authorize: “Ever Gauzy account”
- [ ] Logo `<object>` fallback `logo_Gauzy.png`
- [ ] What’s New hrefs after hard reload (API vs stale SPA)

Often still baked in env (lower priority / web-adjacent):

- [ ] `COOKIE_DOMAIN=.gauzy.co`
- [ ] Desktop/mobile download links on `gauzy.co`
- [ ] `GAUZY_CLOUD_APP`, `REGISTER_URL`, `FORGOT_PASSWORD_URL` on `app.gauzy.co`
- [ ] Desktop app display names containing “Gauzy”

Usually out of scope:

- Ever App Switcher / Ever ID button kit
- `packages/plugins/legal-ui` generated TOS/privacy corpus
- Electron packaging

## Runtime notes (16GB machines)

Prefer split processes over `yarn start` with `--kill-others`:

- API: `yarn nx serve api` with moderate heap
- UI: `yarn nx serve gauzy --configuration=local` with larger heap; disable source maps / HMR if OOM

## Verification commands

```bash
# Brand keys only (avoid dumping secrets)
# DEMO, APP_NAME, COMPANY_NAME, PLATFORM_LOGO, PLATFORM_*_URL, MAIL_FROM_ADDRESS

curl -s http://localhost:3000/api/health
curl -s 'http://localhost:3000/api/changelog' | head
```

Confirm login UI: title, logo object data URL, no `.demo-credentials-*`, What’s New `learnMoreUrl` hosts.
