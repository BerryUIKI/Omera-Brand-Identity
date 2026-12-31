# Omera color system

Use the [11-step Jade scale](../tokens/jade.csv), [JSON values](../tokens/colors.json) and [CSS variables](../tokens/colors.css). Set data-omera-theme to light or dark. Each theme has 26 semantic roles. Preserve F1 fills 600 (#008C78) and 900 (#053F42). Their 2.80 to 1 contrast cannot carry essential distinctions.

| Role | Light | Dark |
| --- | --- | --- |
| Default action (C) | Ink with white label | Near white with ink label |
| Priority action (B) | 700 with white label | 400 with 950 label |
| Underlined link | 700 | 400 |
| Focus ring | 700 | 300 |
| Selected fill and edge | 100 and 700 | 950 and 400 |

Keep media on neutral backgrounds. Reserve accent for one priority action. Pair fills with their on-primary or on-accent labels through hover and press. Leave a surface gap around focused controls. Mark selection with an edge and check. Use boundary for essential edges and divider for decoration. Pair success, warning, error and info with distinct symbols and words. For campaigns set Jade 300 on 900 (7.31 to 1). White on 600 (4.18 to 1) is limited to large text or decoration.

The [contrast report](../tokens/contrast.csv) covers opaque sRGB pairs. All 158 proposed pairs meet their assigned thresholds. The 12 avoid-alone rows flag insufficient standalone cues. The 11 references include intentional failures. Compare unrounded ratios against 4.5 for ordinary text and 3 for large text (18 pt regular or 14 pt bold) and essential non-text cues. Recheck overlays, imagery and focus in context. See [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum).
