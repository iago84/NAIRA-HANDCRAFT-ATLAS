# NAIRA HANDCRAFT ATLAS — PWA implementation

Status: implementation tranche on `docs/editorial-operating-system-v1`.

## Included
- Web app manifest with a stable app ID, standalone display, theme colours and project-site scope.
- SVG application icon and maskable icon.
- Service worker scoped to the GitHub Pages project path.
- Precache of the app shell and static assets.
- Network-first navigation with cached-page fallback and a bilingual offline page.
- Cache-first strategy for same-origin static resources.
- Browser installation affordance through `beforeinstallprompt`, with graceful fallback for iOS instructions.
- Registration only in secure contexts (HTTPS).

## Hosting assumptions
The published site is hosted at `https://iago84.github.io/NAIRA-HANDCRAFT-ATLAS/`. The manifest and service worker deliberately use this project path; root-scoped paths would incorrectly target the GitHub Pages account root.

## Known limitations / release checks
- Current manifest icons are SVG (`sizes: any`). Verify installability on current Chrome/Edge/Android and Safari/iOS. If a target browser requires raster 192×192 and 512×512 icons, add those PNG assets before calling the PWA fully installable across that browser matrix.
- iOS does not expose Chromium's `beforeinstallprompt`; users must use Share → Add to Home Screen in Safari.
- Offline support caches the shell and same-origin assets, not external Google Fonts, Pinterest, YouTube or linked third-party resources.
- The service worker uses a versioned cache. Increment `CACHE_NAME` when changing the shell/cache policy.
- GitHub Pages deployment must complete before testing the hosted service-worker scope. Test direct deep links, first install, update activation, offline reload, and stale cache replacement.

## Test matrix
1. HTTPS hosted installability and manifest validation.
2. Android Chrome: install prompt, icon, standalone launch.
3. Desktop Chrome/Edge: install and standalone launch.
4. iOS Safari: manual add-to-home-screen flow.
5. Offline: cold start after one successful online visit, cached navigation, uncached navigation fallback.
6. Accessibility: keyboard focus, touch targets, language toggle, screen-reader labels.
7. GitHub Pages project path: no requests escape to `/` for Atlas-owned resources.

The PWA implementation is a functional first tranche, not a claim that every browser/device combination has been certified.


## Search index and visual assets — December 2026

The Pages build now runs `scripts/build_search_index.py` before uploading the site artifact. The generated `data/search-index.json` is cached in the versioned service-worker shell, alongside the shared resource register and the original Wirework SVG plates. The cache version is incremented when this shell changes. If the generated index is absent, global search reports that the index is unavailable rather than silently presenting an incomplete result set.
