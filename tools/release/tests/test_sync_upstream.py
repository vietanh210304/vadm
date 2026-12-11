"""tools/release/sync_upstream.py: classifier and sync-marker rules.

    python3 -I -m unittest discover -s tools/release/tests -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import sync_upstream  # noqa: E402

classify = sync_upstream.classify_commit


class Classifier(unittest.TestCase):
    def test_pure_torrent_is_skipped_by_scope(self):
        action, reason = classify(
            "Torrents: file priorities per file and folder",
            ["crates/torrent/src/lib.rs", "crates/app/src/torrents.rs"],
        )
        self.assertEqual(action, "skip_scope")
        self.assertIn("torrent/RSS", reason)

    def test_pure_rss_icon_is_skipped_by_scope(self):
        action, _ = classify(
            "Icons: an rss mark", ["crates/app/assets/icons/lucide/rss.svg"]
        )
        self.assertEqual(action, "skip_scope")

    def test_mixed_torrent_paths_go_to_manual_review(self):
        # The PR #2 checksum commit: core fix that also touched torrents.rs.
        action, reason = classify(
            "Downloads: a server's checksum that doesn't match warns",
            ["crates/engine/src/download.rs", "crates/app/src/torrents.rs"],
        )
        self.assertEqual(action, "manual")
        self.assertIn("mixed commit", reason)

    def test_title_keyword_with_core_files_goes_to_manual_review(self):
        action, reason = classify(
            "Queues: a torrent without data doesn't hold its queue's slot",
            ["crates/app/src/queues.rs"],
        )
        self.assertEqual(action, "manual")
        self.assertIn("title mentions", reason)

    def test_magnet_title_with_core_files_goes_to_manual_review(self):
        action, _ = classify(
            "Browser add-on: send clicked magnet links to MDM",
            ["extension/background.js"],
        )
        self.assertEqual(action, "manual")

    def test_core_commit_applies(self):
        action, reason = classify(
            "Engine: a server busy with own connections no longer fails",
            ["crates/engine/src/download.rs", "CHANGELOG.md"],
        )
        self.assertEqual((action, reason), ("apply", ""))

    def test_android_only_is_skipped_by_scope(self):
        action, reason = classify(
            "Android: Gradle waits out Maven Central's 429s",
            ["android/gradle/wrapper/gradle-wrapper.properties"],
        )
        self.assertEqual(action, "skip_scope")
        self.assertIn("Android", reason)

    def test_ci_and_docs_only_is_skipped_by_scope(self):
        action, reason = classify(
            "CI: stop the fuzz build spending the token's REST quota",
            [".github/workflows/ci.yml", "website/index.html"],
        )
        self.assertEqual(action, "skip_scope")
        self.assertIn("out-of-scope", reason)

    def test_scope_title_with_core_files_goes_to_manual_review(self):
        action, reason = classify(
            "Android: shared download engine fix",
            ["crates/android/src/lib.rs", "crates/engine/src/download.rs"],
        )
        self.assertEqual(action, "manual")
        self.assertIn("core files", reason)

    def test_empty_commit_applies(self):
        self.assertEqual(classify("Empty", [])[0], "apply")


class Marker(unittest.TestCase):
    def test_advances_through_resolved_prefix(self):
        outcomes = [
            ("a" * 40, "applied"),
            ("b" * 40, "skipped_scope"),
            ("c" * 40, "already_present"),
        ]
        self.assertEqual(sync_upstream.advance_marker("0" * 40, outcomes), "c" * 40)

    def test_stops_before_pending(self):
        outcomes = [
            ("a" * 40, "applied"),
            ("b" * 40, "pending"),
            ("c" * 40, "applied"),
        ]
        self.assertEqual(sync_upstream.advance_marker("0" * 40, outcomes), "a" * 40)

    def test_first_commit_pending_holds_marker(self):
        outcomes = [("a" * 40, "pending"), ("b" * 40, "skipped_scope")]
        self.assertEqual(sync_upstream.advance_marker("0" * 40, outcomes), "0" * 40)

    def test_no_commits_holds_marker(self):
        self.assertEqual(sync_upstream.advance_marker("0" * 40, []), "0" * 40)


if __name__ == "__main__":
    unittest.main()
