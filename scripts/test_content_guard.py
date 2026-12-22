import tempfile
import unittest
from pathlib import Path

from content_guard import validate_generated_content


class ContentGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.content_dir = Path(self.temp_dir.name)
        (self.content_dir / "what-is-litrpg.md").write_text("---\ntitle: Existing\n---\n")

    def tearDown(self):
        self.temp_dir.cleanup()

    def draft(self, body: str, *, date: str = "2026-07-28", post_type: str = "guide", title: str = "A Useful Guide") -> str:
        return f"""---
title: "{title}"
description: "A specific description for readers."
date: "{date}"
type: "{post_type}"
author: "Editorial"
tags: ["guide"]
featured: false
---

{body}
"""

    def validate(self, content: str, *, allow_sourced_claims: bool = False) -> list[str]:
        return validate_generated_content(
            content,
            content_dir=self.content_dir,
            expected_date="2026-07-28",
            expected_type="guide",
            platform_url="https://example.com",
            allowed_internal_links={"/blog/", "/new-releases/"},
            allow_sourced_claims=allow_sourced_claims,
        )

    def test_accepts_supported_well_formed_draft(self):
        body = (
            "[Example](https://example.com) offers a useful catalog. "
            "[Read more](/blog/what-is-litrpg/). "
            + "Readers can compare clear editorial recommendations. " * 70
        )
        self.assertEqual([], self.validate(self.draft(body)))
    def test_rejects_exact_duplicate_title(self):
        body = "[Example](https://example.com). " + "Useful editorial context. " * 180
        issues = self.validate(self.draft(body, title="Existing"))
        self.assertTrue(any("title duplicates existing post" in issue for issue in issues))

    def test_rejects_near_duplicate_evergreen_title(self):
        (self.content_dir / "dungeon-core.md").write_text(
            "---\ntitle: What Is Dungeon Core Fiction? A Complete Guide\ntype: guide\n---\n"
        )
        body = "[Example](https://example.com). " + "Useful editorial context. " * 180
        issues = self.validate(
            self.draft(body, title="Dungeon Core Fiction: The Complete Reader Guide")
        )
        self.assertTrue(any("title is too similar to existing post" in issue for issue in issues))


    def test_rejects_unsupported_metrics(self):
        body = (
            "[Example](https://example.com) is useful. "
            "According to community data, completion rates are 41% higher. "
            + "Readers can compare clear editorial recommendations. " * 70
        )
        issues = self.validate(self.draft(body))
        self.assertTrue(any("percentage claim" in issue for issue in issues))
        self.assertTrue(any("community-data attribution" in issue for issue in issues))
        self.assertTrue(any("audience-performance metric" in issue for issue in issues))

    def test_rejects_own_data_claims_even_when_sourced_claims_allowed(self):
        lines = (
            "Community data puts this series near the front.",
            "Our database lists it as a standout.",
            "Data from [LitRPGTools.com](https://litrpgtools.com) backs this up.",
            "Our tracking shows readers finish it.",
            "It holds a perfect 5.0 across every volume.",
            "It sits at 4.8 stars on LitRPGTools.",
            "Book 2 carries a 5.0\u2605 mark.",
            "It has a community rating of 4.7 today.",
        )
        for line in lines:
            for allow_sourced in (False, True):
                with self.subTest(line=line, allow_sourced_claims=allow_sourced):
                    body = (
                        f"[Example](https://example.com) is useful. {line} "
                        + "Readers can compare clear editorial recommendations. " * 70
                    )
                    issues = self.validate(self.draft(body), allow_sourced_claims=allow_sourced)
                    self.assertTrue(
                        any(
                            "statistic credited to our own sites" in issue
                            or "community star rating" in issue
                            for issue in issues
                        ),
                        issues,
                    )

    def test_accepts_plain_links_and_opinion(self):
        lines = (
            "Browse the catalog at [LitRPGTools.com](https://litrpgtools.com).",
            "The community there is friendly and the lists are easy to search.",
            "We think it is one of the stronger openers in the genre.",
            "The hero's sword grants a 5% bonus inside the story.",
            "Version 2.0 of the map ships with the second volume.",
        )
        for line in lines:
            with self.subTest(line=line):
                body = (
                    f"[Example](https://example.com) is useful. {line} "
                    + "Readers can compare clear editorial recommendations. " * 70
                )
                self.assertEqual(
                    [], self.validate(self.draft(body), allow_sourced_claims=True)
                )

    def test_rejects_unknown_internal_route(self):
        body = (
            "[Example](https://example.com) is useful. "
            "[Missing](/blog/not-a-real-post/). "
            + "Readers can compare clear editorial recommendations. " * 70
        )
        issues = self.validate(self.draft(body))
        self.assertIn("internal link is not a known route: /blog/not-a-real-post/", issues)

    def test_rejects_wrong_frontmatter_contract(self):
        body = "[Example](https://example.com). " + "Useful editorial context. " * 180
        issues = self.validate(self.draft(body, date="2026-07-27", post_type="news"))
        self.assertTrue(any("frontmatter date" in issue for issue in issues))
        self.assertTrue(any("frontmatter type" in issue for issue in issues))


if __name__ == "__main__":
    unittest.main()
