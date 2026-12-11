#!/usr/bin/env python3
"""Filter, cherry-pick, and bump versions for non-torrent upstream syncs."""

from __future__ import annotations

import datetime as dt
import os
import pathlib
import re
import subprocess
import sys

STATE_FILE = pathlib.Path(".github/upstream-sync-sha")
SUMMARY_FILE = pathlib.Path("SYNC_SUMMARY.md")
CHANGELOG_FILE = pathlib.Path("CHANGELOG.md")
CARGO_TOML = pathlib.Path("Cargo.toml")
CARGO_LOCK = pathlib.Path("Cargo.lock")
VADM_ISS = pathlib.Path("tools/installer/vadm.iss")

TORRENT_PATH_RE = re.compile(
    r"(^crates/torrent/|/torrent/|/(?:torrent|torrents|rss)(?:\.[^/]+)?$)",
    re.IGNORECASE,
)
TORRENT_SUBJECT_RE = re.compile(
    r"\b(torrent|torrents|bittorrent|magnet|libtorrent|dht|tracker|trackers|rss)\b",
    re.IGNORECASE,
)
# Paths that are outside VADM's scope (desktop app + extension + CLI/MCP).
# A commit is only auto-skipped when *every* file it touches is in scope
# categories below; a mixed commit goes to manual review instead of being
# silently dropped.
SCOPE_PATH_RES: list[tuple[str, re.Pattern[str]]] = [
    ("torrent/RSS", TORRENT_PATH_RE),
    (
        "Android",
        re.compile(
            r"(^crates/android/|^android/|\.gradle(\.kts)?$|(^|/)gradle/|AndroidManifest\.xml$)",
            re.IGNORECASE,
        ),
    ),
    ("CI", re.compile(r"(^\.github/(workflows|actions)/|^tools/ci/)")),
    ("lab", re.compile(r"^tools/lab/")),
    ("docs/website", re.compile(r"(^website/|^docs/|\.md$)", re.IGNORECASE)),
]
SCOPE_SUBJECT_RE = re.compile(r"^(Android|CI|Lab|Website|README)\b", re.IGNORECASE)
# Outcomes after which the sync marker may advance past a commit.
RESOLVED_OUTCOMES = frozenset({"applied", "already_present", "skipped_scope"})
WORKSPACE_CRATE_RE = re.compile(
    r'(\[\[package\]\]\s+name = "(?:mdm-[^"]+|vadm)"\s+version = ")([^"]+)(")',
    re.MULTILINE,
)


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    """Run a subprocess capturing UTF-8 output."""
    return subprocess.run(cmd, text=True, capture_output=True, check=check)


def scope_category(path: str) -> str | None:
    """The out-of-scope category a path belongs to, or None for core paths."""
    for category, pattern in SCOPE_PATH_RES:
        if pattern.search(path):
            return category
    return None


def classify_commit(subject: str, files: list[str]) -> tuple[str, str]:
    """Classify an upstream commit as ``apply``, ``skip_scope`` or ``manual``.

    Only a commit whose files are *all* out of scope is auto-skipped.
    Mixed commits (some torrent/RSS paths among core files) and commits
    whose title mentions torrent/magnet/RSS while touching core files go
    to manual review, so their non-torrent parts are never silently lost.
    """
    if not files:
        return "apply", "empty commit"
    categories = [scope_category(f) for f in files]
    if all(categories):
        unique = sorted(set(categories))
        if len(unique) == 1:
            return "skip_scope", f"only touches {unique[0]} files ({files[0]})"
        return "skip_scope", f"only touches out-of-scope files ({', '.join(unique)})"
    torrent_files = [f for f, c in zip(files, categories) if c == "torrent/RSS"]
    if torrent_files:
        return (
            "manual",
            f"mixed commit: {len(torrent_files)} torrent/RSS path(s) among "
            f"{len(files)} files ({', '.join(torrent_files[:3])}); "
            "cherry-pick the non-torrent parts by hand",
        )
    if TORRENT_SUBJECT_RE.search(subject):
        return (
            "manual",
            "title mentions torrent/magnet/RSS but files are core; review by hand",
        )
    scope_subject = SCOPE_SUBJECT_RE.match(subject)
    if scope_subject and any(categories):
        return (
            "manual",
            f"title targets {scope_subject.group(1)} but touches core files; "
            "review by hand",
        )
    return "apply", ""


def commit_files(sha: str) -> list[str]:
    return run(
        ["git", "diff-tree", "--no-commit-id", "--name-only", "-r", sha]
    ).stdout.splitlines()


def advance_marker(base_sha: str, outcomes: list[tuple[str, str]]) -> str:
    """Marker after the contiguous prefix of fully resolved commits.

    ``outcomes`` is (sha, outcome) in upstream order. The marker stops
    before the first pending/conflicted commit so the next run retries it
    instead of jumping over unresolved work.
    """
    marker = base_sha
    for sha, outcome in outcomes:
        if outcome not in RESOLVED_OUTCOMES:
            break
        marker = sha
    return marker


def set_github_output(values: dict[str, str]) -> None:
    """Append key=value pairs to GITHUB_OUTPUT when running in GitHub Actions."""
    out = os.environ.get("GITHUB_OUTPUT")
    if not out:
        return
    with open(out, "a", encoding="utf-8", newline="\n") as f:
        for k, v in values.items():
            f.write(f"{k}={v}\n")


def parse_semver(version: str) -> tuple[int, int, int]:
    """Parse X.Y.Z semver tuple."""
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version.strip())
    if not m:
        raise ValueError(f"Expected X.Y.Z version, got {version!r}")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def bump_version(previous_version: str | None = None) -> int:
    """Ensure workspace version strictly advances past `previous_version` and update files."""
    cargo_text = CARGO_TOML.read_text(encoding="utf-8")
    m = re.search(r'(?m)^version\s*=\s*"([^"]+)"', cargo_text)
    if not m:
        raise RuntimeError("Could not locate version in Cargo.toml")
    current = m.group(1)

    if previous_version:
        cur_tuple = parse_semver(current)
        prev_tuple = parse_semver(previous_version)
        if cur_tuple > prev_tuple:
            next_ver = current
        else:
            next_ver = f"{prev_tuple[0]}.{prev_tuple[1]}.{prev_tuple[2] + 1}"
    else:
        cur_tuple = parse_semver(current)
        next_ver = f"{cur_tuple[0]}.{cur_tuple[1]}.{cur_tuple[2] + 1}"

    new_cargo, n = re.subn(
        r'(?m)^(version\s*=\s*")[^"]+(")',
        rf"\g<1>{next_ver}\2",
        cargo_text,
        count=1,
    )
    assert n == 1
    CARGO_TOML.write_text(new_cargo, encoding="utf-8", newline="\n")

    if CARGO_LOCK.is_file():
        lock_text = CARGO_LOCK.read_text(encoding="utf-8")
        new_lock = WORKSPACE_CRATE_RE.sub(rf"\g<1>{next_ver}\3", lock_text)
        CARGO_LOCK.write_text(new_lock, encoding="utf-8", newline="\n")

    if VADM_ISS.is_file():
        iss_text = VADM_ISS.read_text(encoding="utf-8")
        new_iss = re.sub(
            r'(?m)^(\s*#define\s+AppVersion\s+")[^"]+(")',
            rf"\g<1>{next_ver}\2",
            iss_text,
            count=1,
        )
        VADM_ISS.write_text(new_iss, encoding="utf-8", newline="\n")

    update_changelog_for_release(next_ver)

    set_github_output({"version": next_ver, "tag": f"v{next_ver}"})
    print(f"Bumped version -> {next_ver} (tag v{next_ver})")
    return 0


def update_changelog_for_release(
    next_ver: str,
    summary_path: pathlib.Path = SUMMARY_FILE,
    changelog_path: pathlib.Path = CHANGELOG_FILE,
) -> None:
    """Insert a `## [X.Y.Z] - YYYY-MM-DD` section into CHANGELOG.md from SYNC_SUMMARY.md."""
    if not changelog_path.is_file():
        return
    text = changelog_path.read_text(encoding="utf-8")
    if re.search(rf"(?m)^## \[{re.escape(next_ver)}\]", text):
        return

    bullets: list[str] = []
    if summary_path.is_file():
        in_applied = False
        for line in summary_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("### Applied non-torrent commits"):
                in_applied = True
                continue
            if in_applied and line.startswith("### "):
                break
            if in_applied and line.startswith("- ") and line != "- None":
                bullets.append(line)

    if not bullets:
        bullets = ["- Automated non-torrent upstream sync and maintenance updates."]

    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    section = f"## [{next_ver}] - {today}\n\n### Synced Changes (Non-Torrent)\n\n" + "\n".join(bullets) + "\n\n\n"

    # Insert right before the first versioned heading (preserving `## [Unreleased]` for clean cherry-picks).
    m = re.search(r"(?m)^## \[\d+\.\d+\.\d+\]", text)
    if m:
        updated = text[: m.start()] + section + text[m.start() :]
    else:
        updated = text.rstrip() + "\n\n" + section
    changelog_path.write_text(updated, encoding="utf-8", newline="\n")


def sync_upstream(upstream_ref: str) -> int:
    """Cherry-pick upstream commits since STATE_FILE, in order.

    Processing stops at the first commit that conflicts or needs manual
    review; it and everything after it are listed as pending. The sync
    marker only advances through the contiguous prefix of resolved
    commits (applied, already present, or skipped by scope), so pending
    work is retried on the next run instead of being jumped over.
    """
    base_sha = STATE_FILE.read_text(encoding="utf-8").strip()
    upstream_head = run(["git", "rev-parse", upstream_ref]).stdout.strip()

    if base_sha == upstream_head:
        print("No new upstream commits.")
        set_github_output(
            {
                "action": "noop",
                "applied": "0",
                "skipped": "0",
                "conflicted": "0",
                "pending": "0",
            }
        )
        return 0

    commits_raw = run(
        ["git", "log", "--no-merges", "--reverse", "--format=%H\t%s", f"{base_sha}..{upstream_head}"]
    ).stdout.splitlines()
    commits = [line.split("\t", 1) for line in commits_raw]

    applied: list[tuple[str, str]] = []
    skipped: list[tuple[str, str, str]] = []
    pending: list[tuple[str, str, str]] = []
    already_present: list[tuple[str, str]] = []
    outcomes: list[tuple[str, str]] = []
    conflicted = 0

    for index, (sha, subject) in enumerate(commits):
        short = sha[:8]
        action, reason = classify_commit(subject, commit_files(sha))
        if action == "skip_scope":
            skipped.append((short, subject, reason))
            outcomes.append((sha, "skipped_scope"))
            continue
        if action == "manual":
            pending.append((short, subject, reason))
            outcomes.append((sha, "pending"))
        else:
            cp = run(["git", "cherry-pick", "-x", sha], check=False)
            if cp.returncode == 0:
                applied.append((short, subject))
                outcomes.append((sha, "applied"))
                continue
            status = run(["git", "status", "--porcelain"], check=False).stdout
            if not status.strip():
                run(["git", "cherry-pick", "--skip"], check=False)
                already_present.append((short, subject))
                outcomes.append((sha, "already_present"))
                continue
            run(["git", "cherry-pick", "--abort"], check=False)
            conflicted += 1
            pending.append((short, subject, "cherry-pick conflict; resolve by hand"))
            outcomes.append((sha, "pending"))
        # Stop at the first unresolved commit: later commits may depend on
        # it, and the marker must not jump over it. List the rest as
        # pending (not attempted) so every commit is accounted for.
        for rest_sha, rest_subject in commits[index + 1 :]:
            pending.append(
                (
                    rest_sha[:8],
                    rest_subject,
                    "not attempted: an earlier commit is pending",
                )
            )
            outcomes.append((rest_sha, "pending"))
        break

    marker = advance_marker(base_sha, outcomes)
    STATE_FILE.write_text(f"{marker}\n", encoding="utf-8", newline="\n")

    lines = [
        f"Upstream sync from `{base_sha[:8]}` to `{upstream_head[:8]}`.",
        "",
        f"Sync marker: `{base_sha[:8]}` -> `{marker[:8]}`"
        + (" (held before pending commits)" if pending else ""),
        "",
        f"### Applied non-torrent commits ({len(applied)})",
    ]
    lines.extend([f"- `{s}` {subj}" for s, subj in applied] or ["- None"])

    lines.extend(["", f"### Skipped by scope ({len(skipped)})"])
    lines.extend([f"- `{s}` {subj} ({why})" for s, subj, why in skipped] or ["- None"])

    lines.extend(["", f"### Already present ({len(already_present)})"])
    lines.extend([f"- `{s}` {subj}" for s, subj in already_present] or ["- None"])

    lines.extend(["", f"### Pending manual review ({len(pending)})"])
    lines.extend([f"- `{s}` {subj} ({why})" for s, subj, why in pending] or ["- None"])

    SUMMARY_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    if pending:
        action = "pr"
    elif applied:
        action = "auto_verify"
    else:
        action = "marker_only"

    set_github_output(
        {
            "action": action,
            "applied": str(len(applied)),
            "skipped": str(len(skipped)),
            "conflicted": str(conflicted),
            "pending": str(len(pending)),
            "already_present": str(len(already_present)),
            "upstream_head": upstream_head[:8],
            "marker": marker[:8],
        }
    )
    print(
        f"Sync summary ({action}): {len(applied)} applied, {len(skipped)} skipped by scope, "
        f"{len(already_present)} already present, {len(pending)} pending "
        f"({conflicted} conflicted), marker {base_sha[:8]} -> {marker[:8]}"
    )
    return 0

def main() -> int:
    if len(sys.argv) >= 2 and sys.argv[1] == "--bump-version":
        prev = sys.argv[2] if len(sys.argv) >= 3 else None
        return bump_version(prev)
    if len(sys.argv) < 2:
        print("Usage: sync_upstream.py <upstream_ref> | --bump-version [prev_version]", file=sys.stderr)
        return 2
    return sync_upstream(sys.argv[1])


if __name__ == "__main__":
    raise SystemExit(main())
