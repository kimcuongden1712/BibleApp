# Native Figma revision pending

Recorded 25/10/2026 after the user requested revisions from `docs/08-danh-gia-ux-va-do-phu-requirements.md`.

The existing file is `HEP1h675BGTd6rVhVtn4H4`. Continue session `275fff3a-db77-45b8-bff8-53aebef6bf1b`; do not create a replacement file or session. Current page: `0:1`; screens section: `2:229`.

## Confirmed blocker

`whoami` confirmed the Starter plan. One focused `use_figma` repair call was rejected with: “You've reached the Figma MCP tool call limit on the Starter plan.” The call did not execute. No native edit, retry loop, paid upgrade or new file was performed.

The existing 22 frames and 477 reactions remain as previously committed. These counts are structural evidence and do not mean the unresolved picker layout or every navigation route passed QA.

The parent also authorized checking the ordinary editor UI as a fallback. A separate hidden Figma browser tab loaded the file, but the UI was a guest editor displaying “Sign up to comment, edit, inspect and more.” No authenticated edit session or design property panel was available. The check stopped without login, permission changes or native mutations; the temporary tab was closed. Evidence: `design/screens/figma-ui-guest-blocker.png`. The Figma MCP connection is authenticated; this browser guest state is a separate blocker and must not be described as a disconnected plugin.

## Resume order

1. Load `figma-use` and relevant references. Apply `04-number-cell-repair.js` to existing NumberCell instances only. Main component IDs: `2:206`, `2:208`. Expected cell size: 52 × 48. Return every mutated ID and size evidence.
2. Visually verify the affected native picker frames: chapters `3:325`, verses `3:506`. Their known defect is instance sizing, not the main-component dimensions. Preserve cell labels and reactions.
3. Reconcile the remaining designer changes from the reviewed HTML revision: readable UI labels, 48px control targets, compact reader chrome, a clear bookmark action/hint, search editing that preserves text, state-dependent empty copy and factual source metadata. Native click-through is illustrative; do not imply live alias search or storage logic has been implemented by changing static text.
4. Inspect the changed reader `3:8`, search `3:690`, empty search `3:1115`, appearance `3:863`, dark reader `3:944` and info `3:1349` frames. Use auto layout and loaded current fonts before edits. Avoid rebuilding valid frames/components.
5. Take one post-fix screenshot of each materially affected composition, then update `design/figma-handoff.json` only with verified results.

Do not mark native revisions complete until the repair has executed and the affected screenshots pass. The separate HTML prototype can be reviewed and tested while the native tool limit remains blocked.
