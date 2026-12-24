# Sync summary — v0.6.18

Upstream MDM `214b1356..4d684b80` (91 commits), frozen 2026-12-23. Marker advanced to `4d684b8049b0d13f6ccf19b76fed4d950d9651ba`; nothing pending.
Taken/adapted: 67 (adapted by hand: 31). Skipped by scope: 24.
Torrent/RSS/Android/phone/macOS/CI/docs/website/help/upstream release changes excluded; mixed commits adapted with those parts dropped. i18n catalogs merged only for rows VADM keeps (en regenerated, 2746 texts; 35 new rows per catalog in the last range, 169 upstream translations taken, the rest English until translated).

## Taken / adapted

- `7e86441f` Videos: a merge yt-dlp skipped (ffmpeg unusable) keeps the streams and says why (#3540) (#3571)
- `e9d7081d` Windows: browser integration is set up without reg.exe (registry tools policy) (#3574)
- `c9e5c92a` (adapted) Videos: a file with no picture under a video's quality isn't Complete (#2731) (#3576)
- `38f3088b` Downloads: a CDN's copies under their own ETags no longer stop a download as a changed file (#3486, #3535) (#3575)
- `0330c384` (adapted) Idle: hidden and idle, MDM stops waking the computer (#2729, #2735) (#3579)
- `2ddcba3b` (adapted) Browser add-on: Media on this page follows MDM's minimum size for the sounds a page played (#3572) (#3588)
- `06969831` (adapted) i18n(pt-br): translate 6 missing Brazilian Portuguese strings (#3573)
- `4e686c1a` Translations: catch missing catalogs and blank translations before release (#3493)
- `496e7b3a` A killed run's cookie file no longer fails the next look-up (#3442)
- `33ebee5b` Release tools: keep version edits inside the workspace package table (#3492)
- `deae9182` Release tools: reserve README when naming changelog entries (#3491)
- `b8e8a54f` (adapted) Translations: the waiting Weblate suggestions, Arabic المتصفح, Turkish Bitiş seçenekleri (#3591)
- `f75c0eda` (adapted) macOS: downloads to an SMB share save their progress and finish (#3252) (#3596)
- `07446136` (adapted) Headless: the browser's Download video button downloads the video (#3607)
- `be442a4a` Video pieces: a site rule's headers reach a video's pieces and playlist (#3285) (#3508)
- `bb18e992` (adapted) Ask under MDM's own name when a server hangs up on browsers (#3490)
- `80da3062` Planner: a part with no speed yet counts as the average, not 1 byte/s (#3488)
- `e99204a3` (adapted) Thousands of downloads deleted at once no longer freeze or crash MDM (#3368) (#3614)
- `1f313cb0` Video pieces: a piece holding no media is asked again, not saved (#3146) (#3226)
- `7ef53a7d` Firefox: the Download video button's ✕ stays inside its frame (#3249) (#3617)
- `8f2ce815` Command line: learn a server's connection limit, as the app does (#3471)
- `ade8ecd9` (adapted) Archives: Open on an extracted and removed archive opens its folder (#3391) (#3415)
- `2087c7fd` aria2 RPC: a User-Agent or Referer header wins over the option of its name (#3278) (#3330)
- `2ac5dda9` Clipboard: a copied link on a site left to the browser isn't offered (#3245) (#3342)
- `b77e5286` (adapted) Site rules: a rule's headers follow the rule more closely (#1778) (#3619)
- `3f2310d7` Browser add-on: a window a page uses itself stays open when MDM takes a file from it (#3609)
- `654a667d` Browser add-on: check the size of form downloads after encoding (#3497)
- `40fb7a65` (adapted) Add URL page files: stays open while reading, no files adds nothing, the typed sign-in goes with the files (follow-up to #3082) (#3091)
- `06bcbefa` Add-on: Download selected links takes addresses written as text (#3612)
- `b1b524d1` Browser add-on: apply the configured file types to encoded remote links (#3500)
- `b8be0a93` (adapted) Browser add-on: collect links in inline SVGs with the page links (#3499)
- `59f09245` Browser add-on: keep Alt-click downloads in the browser when a link loses its fragment (#3559)
- `384084eb` Browser add-on: Firefox's very large forms are never sent again empty (#3634)
- `6c3a6bc2` (adapted) Videos: MDM repairs its own ffmpeg when it can't start, and the download goes on (#3540) (#3636)
- `57983148` (adapted) A crash inside the Direct3D 12 driver moves MDM to OpenGL, and a good card is tried again the next day (#3640)
- `e4a8bee9` Tests: the aria2 RPC tests try no port while a program starts (#3642)
- `a6f3fde6` A declared video that is gone leaves the page's own find standing (#3631)
- `22cfae57` Add-on: a forum's login button works again: no load of its own in an empty frame (#3638) (#3644)
- `cb6d11a5` (adapted) Tests: an App made by a test ends with it, so the 32-bit Windows tests fit in memory again (#3641)
- `56e31f2c` A stream's connections wait out a busy server's pause together (#3633)
- `83be189b` Subtitles put into the video keep their names and language codes (#3632)
- `e6461606` Skip trick-play preview playlists and prefer the master playlist (#3630)
- `d61c8a13` Windows: a window frozen waiting for the graphics card moves MDM to OpenGL (#3345) (#3648)
- `62d17369` (adapted) Files of deleted downloads no longer stay behind when MDM closes during the delete (#3639)
- `10c2cca9` An extracted and removed archive isn't shown as missing (#3653)
- `29a00b2f` Videos: a site rule's headers are handled more carefully when a video's server redirects (#3661)
- `405c3b45` Chinese and Japanese: a line fills up before a word in Latin letters (#3485) (#3584)
- `eb6c91e5` Check for updates: release notes without their <details> tags (#3246) (#3582)
- `61778e33` Helpers: a moved portable copy finds the helpers it brought along (#3273) (#3583)
- `19fe8304` A quick click on a scroll bar is never lost (#3659)
- `c372d8d1` (adapted) Deleted files: torrents and replaced files finished at the next start, and a kept file no longer deleted with a similar video (#2728, #2732) (#3665)
- `0c22414c` Say why Chrome and Edge can't connect while Firefox does (#3658)
- `d746e198` (adapted) The download window even and sharp at every display scale, MDM's logo in every title bar (#3655)
- `ffebe3a5` Windows: the notification area icon never holds the window up, and comes back when refused (#3647)
- `cea1a0d7` Windows: the wheel reaches an open list whatever "Scroll inactive windows" says (#3664)
- `6a81c51d` (adapted) Windows: Open folder uses the Explorer window already open on the folder (#3627) (#3660)
- `0f281349` (adapted) Queues: an icon of its own for each queue, and Download later remembers the queue chosen (#3672) — phone sheet/snack dropped
- `1aa237b4` (adapted) Windows 7: MDM no longer closes when Options opens while an accessibility tool is running (#3673) — accesskit/accesskit_windows patch taken, accesskit_android dropped
- `617f99b3` (adapted) Drop-down lists that are too long for the screen scroll inside it (#3628)
- `95447fa5` (adapted) Download video: a second video waits for its turn instead of taking the open window (#3667) — torrent/phone fields dropped, tests adapted to VADM harness

- `36f86392` (adapted) Update: a portable copy's update stopped at any moment leaves a VADM that starts (#3668) — program names adapted to vadm/vadm-nmhost/vadm-firefox.xpi; lab scripts dropped
- `e4de320f` (adapted) List: a "No." column that numbers the downloads as shown (#3678) — NUMBER is slot 12 of VADM's 13 columns (no Source/Peers/Share ratio/Upload speed); layouts saved before it keep their columns, No. first and hidden
- `61c5330b` (adapted) Make the browser bypass key configurable in Options → General → Keys (#3599) — torrent/magnet rules and the magnet click handler dropped; page.js learns the stored rules in every browser
- `ec90187a` Several download windows open over each other, a step apart (#3680)
- `1b6b9e52` (adapted) Notification area: VADM without its icon (View, Tray icon) (#3679) — General rows use upstream's compact GENERAL_TOP/GENERAL_STEP layout; notices say VADM
- `ebf819ff` (adapted) Download video: Thumbnail only saves a video's picture (#3686) — phone quality sheet and labserver dropped; videodlg desktop hunks applied onto VADM's file
- `4d684b80` (adapted) A download whose file is gone no longer offers what needs the file (#3698) — Android Share, phone and torrent menu parts dropped

## Skipped by scope

- `637d7191` Android: Browser settings open without loading a page under them (#3532) (#3587) — Android
- `208f8144` Website: report unreadable sitemaps and continue checking other languages (#3495) — Website
- `f202e326` Website: validate language links and preview images against the built site (#3496) — Website
- `baa2f3c1` Benchmarks: exclude wrong-size downloads from plotted timings (#3558) — Benchmarks
- `dd2962c1` macOS: the Delete key removes the selected downloads, with Shift their files too (#3562) (#3600) — macOS
- `c50342e2` Translations live in the repository only: the Weblate bridge removed (#3592) — Weblate bridge removal — VADM i18n pipeline left unchanged
- `12cae24e` CI: changed tests run with their crate's examples built, as cargo test does (#3602) — CI
- `07ff6767` Android: the browser opens without a black screen or a freeze while it starts (#3608) — Android
- `b5eac107` CI: every pull request gets a "CI passed" result, and CODEOWNERS (#3613) — CI
- `a131edfd` macOS: every shortcut shows the Mac's own signs, in every language (#3621) — macOS
- `37a71433` CI: the released Mac downloads are tried again under their new names (#3623) — CI (Mac)
- `ee3324ce` Browser add-on: respect torrent settings when the file extension is encoded (#3498) — torrent settings only; VADM extension has no torrent rule
- `3dc17e8f` Android: Click'n'Load in MDM's own browser (#2743) (#3629) — Android Click’n’Load / phone handoff
- `6b8cf5ce` Android checks: a crash of the screen-reading tool isn't taken for a hang (#3657) — Android checks
- `90c4b089` Linux: dialogs that can be resized float again on tiling window managers (#3615) (#3643) — Linux
- `9f2897f9` Roadmap: each change's line is a file of its own in roadmap/ (#3662) — Roadmap/docs
- `1cb7a09f` Linux: closing the main window hides it on Wayland window managers without a taskbar (#3654) — Linux
- `10b86538` Android: take the downloads other browsers hand over (#2173) (#3645) — Android
- `b079fa28` CI: a slow Ubuntu mirror is left for the next one in a set time (#3669) — CI
- `06d7ec44` Android: MDM from GitHub updates itself in the app (#3675) — Android
- `d1cdc7bb` Tray: KDE keeps "Show only in popup" across restarts (#3150) (#3178) — Linux/KDE only
- `ea7841bd` Torrents: the speed follows the bytes that arrive, not whole checked pieces (#3670) (#3687) — torrent
- `2cc0a21f` fix(macos): strip quarantine and rollback on DMG update swap failure (#3652) — macOS
- `c5dd9cf9` Linux: windows take a screen scale that arrives late (#3676) (#3693) — Linux-only winit rev bump; VADM keeps its winit rev
