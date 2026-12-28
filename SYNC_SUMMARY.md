# Sync summary — v0.6.20

Upstream MDM `ca27fb3a..d891c222` (54 commits), frozen 2026-12-26. Marker advanced to `d891c222`; nothing pending.
Taken/adapted: 40 (adapted by hand: 17). Already present: 0. Skipped by scope: 14.
Torrent/RSS/Android/phone/macOS/CI/docs/website/help/upstream release changes excluded; mixed commits adapted with those parts dropped (phone sheets/pages, torrent toolbar button and watch settings, magnet bypass, .mdm.* names renamed to .vadm.*). i18n en catalog regenerated; extension locales regenerated from catalogs.

## Taken / adapted

- `4ff0f1aa` (adapted) Android and Linux: a video look-up isn't stopped while it still works (#3776)
- `e0a13880` (adapted) Windows: MDM starts itself and other programs whatever standard handles it was given (#3814)
- `79a30c78` (adapted) Site rules: a choice about unprotected (http) addresses (#3692)
- `854a4581` (adapted) Videos: a paused video deleted with its files leaves no pieces behind (#2731) (#3745)
- `d44f516f` YouTube: "The page needs to be reloaded" is asked once more without the browser's cookies (#2973) (#3756)
- `f7ea2c1b` (adapted) Download File Info: the download complete sound plays once, after Start (#3703)
- `3d6557ba` (adapted) Download complete: a download's own tick decides, also when Options has it off (#3759)
- `3140d4cc` Preview pane: it no longer jumps while the mouse moves (#3526) (#3761)
- `1e0fe444` (adapted) YouTube: a look-up that gets nothing says what may be why and what to try (#2731) (#3811)
- `91c0f275` A new download address is compared with what is already downloaded (#3733)
- `f87586e4` A failed video, started again, leaves another program's file alone (#2731) (#3747)
- `e43872e3` (adapted) Deleted files: what a full disk refused to record is recorded as the files go (#2728) (#3777)
- `94c9abea` Number boxes: left empty, they show the number they had (#3796)
- `37786f58` aria2 RPC: MDM's log says why a request was refused (#3823)
- `1f4bb964` Every video of a page that holds several, such as a store page's trailers, not only the first (#3818)
- `9c1508ca` (adapted) No "download complete" sound for an archive cancelled as its test ends (#3898)
- `51462190` Tests: a stalled connection's test allows for a computer that stands still (#3900)
- `ccecf3c3` Downloads go on over links that work only a few times, also when a refusal comes first (#3909)
- `68b6ce95` Forms: the browser's final address gets the Referer a browser sends (#3298) (#3766)
- `70b6526d` itch.io: downloads go on when their address expires (#2730) (#3778)
- `69f458b7` (adapted) View, Toolbar: choose the toolbar's buttons, their order and their look (#3744)
- `c3d3a114` (adapted) Arabic file names keep their extension after them in the list, Download File Info and messages (#2685) (#3765)
- `4cb992c6` (adapted) Layout direction: left to right or right to left, whatever the language (#3746)
- `97163ab1` The Categories' small icons sharp at every display scale, in every theme (#3748)
- `7b2b3b03` The toolbar's, headers' and scroll bars' small arrows sharp at every display scale (#3769)
- `67698be0` (adapted) Download video: its notes with a link show whole in every language (#2731) (#3780)
- `00ec50f1` (adapted) i18n(vi): 31 machine-translated texts corrected (#3897)
- `ffc56774` (adapted) Video helpers: a picked yt-dlp that is too old is refused, and one that may be out of date is named (#2731) (#3810)
- `0157305c` Browser add-on: a page title cut inside an emoji no longer stops a download (#2731) (#3903)
- `b2451a97` (adapted) Bypass key: a link inside a web component is left to the browser too (#3886)
- `e76b9fba` Browser add-on: WebM, FLAC and Opus files the browser would play are taken like MP4 and MP3 (#3887)
- `0f60d97e` Video button: a stream address in a script's string no longer ends in a backslash (#3888)
- `88559ba8` aria2 RPC: a download sent with an option MDM doesn't know is added (#2730) (#3901)
- `000cc5d7` (adapted) Add URL: OK and Cancel no longer cover the rest in right-to-left languages (#2729) (#3902)
- `48bd545f` Command line and AI assistants: --private's help no longer says the download isn't saved (#3894)
- `eb22eb4a` Videos: a long video whose addresses expire more than five times goes on to its end (#2731) (#3908)
- `c6a5e5b2` Site rules: a rule or an exception for bücher.de applies to its downloads (#3892)
- `3b774e0b` Zip preview: UTF-8 file names are read right when the ZIP doesn't mark them so (#2730) (#3906)
- `380f73c1` Import and Link grabber: an address with an apostrophe is read whole (#3043) (#3907)
- `d891c222` Add URL: a Tumblr video's own address is downloaded as a file, not sent to Download a gallery (#3893)

## Skipped by scope

- `0d79d875` Torrents: excluded file names apply to every torrent added without asking, and show (#3732) — torrent excluded file names.
- `bbda41d1` Torrents: a Seeds column, seeds apart from other peers, and each peer's country (#2738) (#3734) — torrent Seeds column/peers.
- `0e78fec1` Android browser: Home in its bottom bar, as in the app's (#2736) (#3799) — Android browser.
- `08797ff5` Android: a download handed over by another app opens over an open sheet (#3774) — Android/phone sheet stacking.
- `1676cbc1` Android: Settings know the block lists are there before the browser opens (#2736) (#3802) — Android block lists.
- `c90350de` Torrents: add one from its info hash alone (#3792) — torrent info hash add.
- `812a0536` List: the Source column says Magnet for a torrent added from a magnet link (#3807) — torrent Source column Magnet.
- `0d4b7854` Torrents: the watched folder works out of sight, with settings of its own (#3735) — torrent watched folder.
- `ec2d3777` Website and README: MDM is on Google Play (#3911) — website/README Google Play.
- `6bbdab21` Tests: Android's emulator test waits until the screen has turned (#3913) — Android emulator test.
- `d6f0ffb2` README: MDM for Android is on Google Play (#3914) — README Android Google Play.
- `7a239bb4` Debrid torrents: stopping several at once no longer freezes every download (#2730) (#3905) — debrid torrents (no debrid/torrents.rs in VADM).
- `571d7444` Torrents: a magnet link that also names another network's hash is looked up, not refused (#3891) — magnet/torrent hash lookup.
- `a2db3f93` Torrents: one stopped while it is still starting really stops (#2732) (#3904) — torrent stop while starting.
