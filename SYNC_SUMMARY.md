# Sync summary — v0.6.19

Upstream MDM `4d684b80..ca27fb3a` (30 commits), frozen 2026-12-25. Marker advanced to `ca27fb3a`; nothing pending.
Taken/adapted: 15 (adapted by hand: 10). Already present: 1. Skipped by scope: 14.
Torrent/RSS/Android/phone/macOS/CI/docs/website/help/upstream release changes excluded; mixed commits adapted with those parts dropped (debrid magnet code, phone rename sheet, videophone, crash auto-send, accesskit_android/librqbit patch blocks). i18n en catalog regenerated; extension locales regenerated from catalogs.

## Taken / adapted

- `65341ed3` Videos: a web page sent instead of a piece is asked for again, not joined in (#3708)
- `9da6241e` Videos: sounds without a rate go by the number in their name (#3244) (#3715)
- `16756290` (adapted) Browser: the direct video button follows "Show start download dialog" (#3383) (#3416)
- `2abdd441` (adapted) Options → Save to: "Change folder on last selected" is each category's own (#3271) (#3709)
- `c430e6b3` (adapted) A graphics card's reset leaves MDM hidden or minimized as it was (#3716)
- `6db20571` Refresh download address: a copy already found the same is the same file (#3717)
- `4eb350b2` Video button: each of a page's players downloads its own video (#3244) (#3720)
- `f7abdd0f` (adapted) Browser add-on: the chosen bypass key, in the popup and on a new page (#3704)
- `8185600a` (adapted) Android: a rename on the phone could replace another file without asking (#3824)
- `fdc28895` (adapted) Headers with letters beyond ASCII are sent as they came with http 1.6.0 too (#3706)
- `e4a4310c` (adapted) Windows: a click counts where the pointer comes back, and windows don't wait for Explorer (#2728) (#3772)
- `7ba29df9` (adapted) Crash monitor: keep reporting after a dump the app lived through (#3407) (#3506)
- `589218d1` (adapted) Windows: smooth text has even spaces between its letters (#2729) (#3849)
- `f3607da7` (adapted) Subtitles of many videos: a file of addresses or a playlist, each in its own language (#3699)
- `e2de6272` Archives: a good archive is no longer called damaged (#3448) (#3754)

## Already present

- `c9f4a086` Tests: the app's tests compile again on main (#3724) — the `&runtime()` fix is already in the adapted 16756290 test.

## Skipped by scope

- `b95adbd8` Safari add-on: its scripts load whatever the Mac's language is (#3702) — Safari/macOS add-on only.
- `f55273f7` Dependencies: Bump the actions group with 4 updates (#3594) — CI workflow dependency bump.
- `0967c56f` Dependencies: Bump actions/deploy-pages from 4.0.5 to 5.0.1 (#3595) — CI workflow dependency bump.
- `84d4ef75` A torrent's File Properties: no button covers Last try or Result (#3691) (#3721) — torrent File Properties only.
- `b9de609b` Android: a page the phone leaves black is noticed and drawn without the graphics chip (#3705) — Android/phone browser.
- `a4ec9239` macOS: Quick Look on Space for a finished download (#3682) — macOS-only Quick Look.
- `b19a25e0` Tests: a torrent without peers is watched once its files are checked (#3868) — torrent tests.
- `e8914825` Tests: the two torrent delete tests no longer take each other's message (#3861) — torrent delete tests.
- `9e587cc4` CI: review catches for a patched crate the build doesn't use, and for headers made from text (#3740) — CI lint tooling.
- `cda9d773` Tests: a torrent's blocks are counted once its first check is over (#3873) — torrent tests.
- `83ad534d` CI: the phone browser's tests run too (#3828) — CI / phone browser tests.
- `aaffbb18` Android 13 and older: a download over in a moment no longer closes the app (#3862) — Android.
- `1f7bdadb` Magnet links: the log says how the wait for the details goes (#3722) — magnet/torrent lookup.
- `ca27fb3a` Android: the first frame no longer waits for the video tools to be unpacked (#3775) — Android.
