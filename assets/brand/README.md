# Brand assets (ADE-62) — draft for Aden's approval

App icons, splash screens and store artwork, generated from one source mark.
**This is a draft identity**: the existing live favicon/logo files are not in this
repo yet (see ADE-1), so this mark was drawn fresh on the app's dark theme colour
`#0b1220` from the web manifest. Aden: approve, tweak or replace it before any
store submission. Nothing here is wired into the app.

## Contents

- `icon.svg` — source mark (white P in a ring over yellow/green kerb stripes)
- `generate.py` — regenerates every PNG below (`python3 generate.py`, needs Pillow)
- `ios/icon-*.png` — iOS icon set including 1024px marketing icon
- `android/adaptive-foreground-432.png`, `adaptive-background-432.png`,
  `monochrome-432.png` — Android adaptive + themed icon layers
- `android/icon-512.png`, `icon-192.png` — Play/store and PWA sizes
- `splash/splash-*.png` — portrait splash screens (1290×2796, 1179×2556,
  1080×2400, 750×1334), centred mark on `#0b1220`
- `play-feature-graphic-1024x500.png` — Google Play feature graphic

## Not included, deliberately

- **Store screenshots.** Real screenshots need the real app; the full app source is
  not in this repo yet (ADE-1) and screenshots must not be faked. Capture them on
  device once ADE-1/ADE-29 land, at the stores' required phone sizes (and tablet
  if supported).
- Wiring into Capacitor/PWA manifests — that belongs with the native project
  (ADE-56) and the PWA install work (ADE-42), after Aden approves the mark.
