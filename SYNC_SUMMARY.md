Upstream sync from `b38b3342` to `927a5cb0`.

Sync marker: `b38b3342` -> `a353dd3f` (held before pending commit 7e2b1ce6)

### Applied non-torrent commits (6)
- `3da7978f` Download File Info: the folder and the file name in two boxes, and its size kept per scale (#3127) (conflicts resolved: i18n/po dropped as in VADM, dialogs.rs phone branch removed, settings kept per scale; the conflict union's stray upstream `settle_torrent_handler` was dropped again)
- `94de069d` Delete: an Options box to delete files for good, and the question says why (#2661) (#3125) (conflicts resolved: phone_delete_files dropped, crash-send row absent in VADM so only the page shift kept, Options table y values shifted in VADM's explicit-y table)
- `f0417a6f` YouTube: a Look up that finds no format for want of a JavaScript runtime says so and offers Node.js (#3108) (#3128) (conflicts resolved: look_up_failed/show_sample_failure ported to VADM's inline runtime_note, phone quality sheet dropped)
- `771c2b6b` Windows: ffmpeg comes in the installer and the zips, placed at the first start (#2350) (#3143) (conflicts resolved: build.ps1 bundled-ffmpeg adapted to VADM's single-ISCC flow, vadm.iss carries ffmpeg.zip, README/ROADMAP branding kept; the synced test and the installer task are VADM's: `crates/tools/src/ffmpeg.rs` reads `tools/installer/vadm.iss`)
- `d822e274` Dialogs: Enter on a focused check box, radio button or tab presses OK only, as in Windows (#3182)
- `927a5cb0` Setup and uninstall: wait for every copy of MDM's program to end, its crash monitor included (#3174) (applied to `tools/installer/vadm.iss` and its `changes/` note; only upstream's `mdm.iss` name differs)

### Skipped by scope (16)
- `a353dd3f` Torrents: protocol encryption, web seeds, and a stop once enough other seeds share (#3131) (pure torrent)
- `85e16aad` Torrents: the download window's Files tab picks several files, Space ticks them, right-click sets their priority (#3133) (pure torrent)
- `d7167a08` Torrents: leave magnet links to another program (Torrent settings switch) (#3134) (pure torrent; VADM already hands magnets to the OS default handler)
- `c3bfa505` Torrents: MDM asks about Windows Firewall the first time a torrent starts (#3135) (pure torrent)
- `ac840575` Docs, README and website for 0.6.0 (#3148) (docs/website only)
- `ec8accee` Torrents: encrypted connections with qBittorrent and other libtorrent clients (#3131) (#3153) (pure torrent)
- `17bf11df` Docs pictures: every window taken again from main for 0.6.0 (#3147) (#3149) (docs/website only)
- `e69523d4` Website: SEO for the 0.6.0 launch, a check on every build, macOS stated plainly (#3158) (docs/website only)
- `99f66493` Website: the site's build and its checks also run on pull requests, with real sitemap dates (#3160) (CI only)
- `070586e0` Help: a page for every Options page, every setting explained, and arrows in the help's pictures (#3161) (docs/website only)
- `bebf5f4a` Help: torrent settings one by one, the Help menu, and pictures for the features' guides (#3162) (docs/website only)
- `5eb92e3f` Help: how-to guides that answer the questions people search for (part 1, 20 guides) (#3159) (docs/website only)
- `88c90580` Help: nine more how-to guides (part 2, stacked on #3159) (#3164) (docs/website only)
- `76bc2c14` Help pictures: the workflow also runs make.py's own tests (#3167) (CI only)
- `5fc05723` Website: the how-to guides' questions and steps as structured data (#3170) (docs/website only; tools/website/build.py only)
- `6eaa2e3e` Help pictures: a tall enough screen on the runner, the Helpers window, and a fixed day in the Scheduler (#3172) (docs/website only)

### Already present (0)
- None

### Pending manual review (1)
- `7e2b1ce6` Link grabber: magnet links, a queue to choose, Batch download as a tab (#2676, #2678) (#3130) (mixed commit: the Batch-download tab and the grabber's queue row are desktop-relevant, but they are entangled with magnet listing and routing into a torrent flow VADM does not have — magnets go to the OS default handler and aria2 rejects them; the commit also touches `crates/torrent`, `torrents.rs`, `remote.rs`'s `Lookup::from_magnet` and `aria2.rs`. Cherry-pick conflicted; it needs a desktop-only port that decides what Link grabber does with a listed magnet link, then the queue/batch parts can land. The marker is held at `a353dd3f` so the next run retries it.)

### VADM fixes in this sync
- `0a32d2cd` Release: publish only the ffmpeg builds this release made (own --dist) — tools/release/ffmpeg_list.py `own --dist` demanded all 7 OWN_BUILDS but globbed `.zip` even for Linux/macOS `.tar.xz`, and VADM publishes Windows builds only; this is what failed the v0.6.15 publish step. Now it names exactly the builds present in dist (glob by own_archive), and errors only when none are present. Tests added in tools/release/tests/test_ffmpeg_list.py.
- `a07f1f38` Sync: fix the synced installer and settings code for VADM — `crates/tools/src/ffmpeg.rs` reads `vadm.iss` for the bundled-ffmpeg check, and the conflict union's upstream `Settings::settle_torrent_handler` (torrent settings VADM strips) was dropped.
