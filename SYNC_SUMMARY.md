# Upstream sync summary

Manual catch-up of 39 upstream MDM commits
(`026f192c391e90804e56278b363c4d10238e9047..415f0b863bb663ddc22fc170d980751d22c301a3`),
applied on branch `muse/catchup-39`. Scope kept: desktop app + browser
extension + CLI/MCP/remote; no torrent engine/UI, no Android app, VADM
branding preserved. Upstream `i18n/po/**` catalogs, `changes/**` fragments,
README/ROADMAP/website updates were not taken (VADM keeps its own).

Marker: `.github/upstream-sync-sha` advanced to
`415f0b863bb663ddc22fc170d980751d22c301a3` because all 39 commits are
accounted for below.

## Applied (cherry-picked, adapted where noted)

- `92010fae` → `bd92b9e5` Options: Exit when all downloads finish (adapted: "Exit VADM…", torrent-sharing text dropped)
- `975c5b08` → `907be012` Progress window: remember Show / Hide details (phone block dropped)
- `cd7d9ffd` → `f128edf6` Right-to-left text; Download File Info free space (CI lint files not resurrected)
- `e652fd75` → `86501d01` Prepare category folders on installed desktop first start
- `ffbb3a77` → `eda2be4e` Themes: Adwaita/Breeze title bars (step 5)
- `f438cce2` → `2139d12d` Video starts: helpers' lock files off the window thread
- `9084c195` → `e6598afb` Add-on: another extension's download keeps that extension's name
- `27d761ec` → `c3a85556` Refresh download address for videos (adapted: no torrent/remote exclusion exists in VADM; videos are refreshable)
- `2bde81d7` → `0a4220f4` Scheduler: select files with a dragged box (phone constant dropped)
- `8eccade2` → `c2321917` macOS Cmd+W close/hide
- `d29ecf64` → `edaa28fc` Themes: Aero title bar (step 3)
- `a45d4f8b` → `fd38671b` Tables: Scheduler queue list resizes columns (mixed commit: torrent dialog/file-tree parts and Add-magnet shot dropped; `table_cell_text` torrent helper not taken)
- `a1e65b87` → `e7fc107f` Themes: Luna title bar (step 4)
- `6e371a53` → `92fdc780` Browser add-on from Chrome/Edge 109, Firefox ESR 115 (adapted: VADM homepage kept, `minimum_chrome_version` 109, locale branding VADM)
- `8954764b` → `fc1a99f5` Translations (adapted: only rows present in VADM catalogs merged — ru 4, vi 8, it 1; sv rows were for strings VADM does not carry; `.po` files not taken)
- `e8df66ce` → `741b530f` Batch download: typed zeros kept (phone batch dialog not resurrected)
- `11210856` → `31843025` Video stream known only by bitrate has a size from the start
- `5795da0a` → `57556469` Release helper downloads wait out GitHub rate limits
- `a9009010` → `9c5193fa` Traditional Chinese connection-number column 序號 (cherry-pick came up empty after catalog conflict resolution; the zh-hant row applied directly)
- `61a55e7a` → `b469e858` Tables: column titles, wide columns kept
- `4e381b07` → `f26c495e` Themes: Aqua title bar (step 6)
- `1b09cf2f` → `1a5aa056` Tests: each test keeps its own table widths
- `75440a1a` → `3f216732` Engine: server busy with own connections no longer fails a download
- `5781c184` → `5781f3e1` Download windows stack in a corner (adapted: phone sizing and torrent "Keep sharing?" Choice dialog dropped; lab docs-shots change dropped)
- `415f0b86` → `7cd6bd7f` Themes: resizable windows keep client height

## Already present

- `30377d4c` Cargo.lock windows-link naming — cherry-pick empty; VADM already carries the windows-link entries from its windows-sys bump.

## Skipped by scope

- `f352b568` Torrents file priorities — torrent feature, out of scope.
- `b551804a` Lab Windows test-machine helper — lab scope.
- `f02620d3` CI Android editions — Android/CI scope.
- `538059f7` CI fuzz/website quota — CI scope.
- `4a102d74` CI PR artifacts — CI scope.
- `b8b00e0b` CI Weblate import branch — CI scope.
- `88cd4009` CI Linux programs Ubuntu 24.04 — CI scope.
- `ac181d98` Android Gradle Maven 429 — Android scope.
- `0c453708` Android smoke test — Android scope.
- `8d5b0f56` CI User-Agent test unzip — CI scope.
- `0beab3b2` Android Maven Central files — Android scope.
- `0d01fabe` Lab Windows test-machine recovery — lab scope.
- `09011d10` README Luna look/logos/cards — docs/branding scope; VADM README kept.

## VADM-side fixes in the same branch

- `d2462ff5` sync script: mixed commits go to manual review, marker only
  advances through the contiguous resolved prefix, scope skips recorded
  with reasons; unit tests added.
- `0d9b5195` `i18n/en.tsv` regenerated with `tools/i18n/extract.py`.
- `b8380f60` fuzz torrent target/deps removed (referenced nonexistent
  `crates/torrent`).
- `c4058132` Magnet links: validated `magnet:?xt=urn:btih:` links given explicitly
  (Add URL, dropped link, `.url` shortcut) are handed to the OS default
  handler (the user's torrent client) instead of being ignored. Bulk
  clipboard/import lists still skip magnets, so an import never spawns
  the client repeatedly; the extension does not hold magnet clicks,
  so the browser/OS handler reaches the client directly.
- `707b7301` Extension test fake manifest/host-name fix for the
  Chrome 109 awake-port test.
- `49274073` Linux colour-emoji font lookup fix (cherry-picked theme
  code assumed upstream's `fc_lookup` face struct; VADM returns paths).
- `aee2029b` Phone-page batch zeros test dropped (no phone page in VADM;
  it broke the app test build).
