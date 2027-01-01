# Coding agent prompt · Omera desktop UI 1.0

Implement the approved desktop design system in BerryUIKI/Omera. Communicate with the owner in Chinese. Write repository documentation, commits, issues and pull requests in English. Use https://github.com/BerryUIKI/Omera-Brand-Identity as a read-only design source. Read ui/README.md, ui/desktop.json, ui/ui.css, tokens/colors.json and docs/TYPOGRAPHY.md. Open ui/index.html offline and compare all 24 proofs. Record the design revision used.

## Execution order

1. Fetch main and read the client AGENTS.md, engineering handoff, roadmap, performance and migration guidance. Inspect current work and use an isolated worktree from origin/main. Respect concurrent changes. Map each proof to live components and record gaps. Proceed with implementation.
2. Add semantic theme roles and tests. Default to Classic Dark when no preference exists, including on light systems. Keep Classic Light, Jade Dark and Jade Light. Separate palette from appearance. Preserve saved values, explicit system mode and accessibility overrides. Avoid first-paint flashes. Test reloads, legacy settings and system changes.
3. Implement the shell and resizable panes. Use assets/w6/ink.svg or reverse.svg at 68 CSS px wide with automatic height in the desktop toolbar only. Keep F1 separate. Preserve native drag regions, menus and window controls. Use Geist, Geist Mono and system CJK fallback. Keep notices and localize all user strings.
4. Implement gallery, stacks, inspector and comparison (01–10, 16). Preserve fixed tile widths, saved zoom, 200 px reset, virtualization, bounded thumbnail work and fast SQLite startup. Match selection, keyboard behavior, masking and focus restoration.
5. Cover import, settings, filters, tasks, shortcuts and states 17–24. Reuse actual product behavior and data. Keep unsupported actions out of the UI and report gaps. Protect read-only sources, existing imports and file operations. Keep data paths, identifiers, IPC contracts and migrations intact. Do not submit live jobs or ship review fixtures.

## Acceptance

Use small signed Conventional Commits, push frequently and preserve commits through PR merges after required checks. Run the repository checks appropriate to each change. Include pnpm run build and pnpm run test:stack. For cross-layer changes also run cargo fmt --check, cargo clippy --workspace -- -D warnings and cargo test --workspace.

Verify all four themes, 960 × 640 and 1600 × 1024, keyboard-only use, long translations, reduced motion, rapid scrolling, stack expansion, Grid, Waterfall and Table. Check native macOS and Windows behavior where available. Use disposable fixtures. Deliver before/after screenshots, tests, PR links and explicit unverified items. Do not publish a client release.
