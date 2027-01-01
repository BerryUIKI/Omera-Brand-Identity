# Omera Desktop UI 1.0 · Design handoff

Open index.html offline. Arrow keys browse stills. The theme control compares 01/10 and 02/09. Open a proof at half image size for its intended CSS scale. The approved first round is extended with Classic, desktop workflows and platform studies. These are static designs. All art and metadata are synthetic. No user library or server is connected.

## Theme and component contract

Keep appearance (system, light, dark) independent of palette (Classic, Jade). Preserve existing user preferences. Use Classic Dark on first launch without saved preferences. Honor an explicit system appearance. Screen 12 shows a user preference. Classic matches action and value signals in Omera src/design-tokens/tokens.css at workspace baseline 491132c. Selection fills are new. Use the W6 wordmark in either palette. Respect monochrome and high contrast overrides. Reserve amber for favorites and scores. Pair errors with text and recovery. Use separate focus and selection edges. Require visible boundaries for essential inputs. Use a 2 px focus ring and 3 px offset. Honor reduced motion and never rely on hover alone.

Use desktop.json for approved metrics, ../tokens/colors.css for brand roles and ui.css for specimen rules. Body 14/22, data 13/20, navigation 36, buttons 34, icon strokes 1.7 on 24. Preserve the product's 200 px reset and saved zoom. 236 px is the review setting. Calculate columns from available width and 16 px gaps. Hold tile width stable. Collapse details before switching to the 80 px rail. Preserve user pane sizes and restore focus when closing sheets. Keep 960 × 640 usable. At 1600 × 1024 keep both panels open. The Windows study proposes custom chrome only. Preserve native drag and snap zones.

## Interaction acceptance

- Keep virtualized gallery cost bounded to visible rows and small overscan. Preserve selection IDs, scroll anchor and stack expansion on view changes. Waterfall uses source aspect ratios. Fixture crops simulate different proportions. Show complete sources in detail and use synchronized comparison zoom.
- Arrows navigate. Shift-click extends from the anchor. Command or Control toggles individual files. Select all targets loaded items only. Expand stacks before selecting members. Show loaded and filtered counts separately.
- Space or Enter opens details. B and I toggle panels. F toggles favorite. 1–9 rate, Shift+0 sets ten and 0 clears. Slash or Ctrl+F focuses search. Shift+M toggles masking. Never reveal protected thumbnails through overlays. Do not intercept text entry. Escape dismisses the topmost layer and restores focus.
- Import requires an explicit choice of reference or copy. Preview paths, collision policy and totals. Block source mutations on read-only folders. Explain which originals move to Trash. Keep cancellation safe. Separate database removal from file deletion. Never offer unsupported task controls.
- Separate missing prompt values from zero. Preserve whitespace and provide textual change descriptions for assistive technology. Connect ComfyUI only on explicit request. Unknown progress stays indeterminate. Never submit on comparison.
- Validate localized overflow, keyboard-only use, actual contrast, theme persistence, fast scroll, reduced motion, native window behavior and screen readers in production. All strings must use product localization. Mock data and screen layouts do not establish backend capabilities.

## Desktop wordmark

Use W6 at 68 CSS px wide (about 17 px high) in desktop toolbars on both platforms, with intrinsic aspect ratio and at least 8 px clear space. This exception to the 88 px brand minimum applies only to desktop chrome. Keep onboarding, credits and the original SVG unchanged. Use reverse on dark and ink on light.

[Classic Dark](proofs/09.webp) · [Classic Light](proofs/10.webp) · [Jade Dark](proofs/02.webp) · [Jade Light](proofs/01.webp) · [Windows](proofs/16.webp) · [Compact](proofs/07.webp)

## Rebuild

Browse index.html locally. To rebuild PNGs on macOS with Chrome run from the repository root in Bash.

```sh
export D="$(mktemp -d)"
cp -R guide/fonts assets/w6 tokens/colors.css ui/{render.py,ui.css,sheet.png,shot} "$D/"
mkdir "$D/proofs"
(cd "$D" && bash shot $(printf '%02d ' {1..24}))
```

The WebP review copies use quality 90. Mockups use Simplified Chinese. See the [client brief](CLIENT.md).
