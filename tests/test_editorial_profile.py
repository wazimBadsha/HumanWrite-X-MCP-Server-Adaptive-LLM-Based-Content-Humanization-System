import unittest

from engine import PLATFORM_PROFILES, humanize_content


class LinkedInEditorialProfileTests(unittest.TestCase):
    def test_profile_avoids_contrarian_and_career_lesson_defaults(self):
        profile = PLATFORM_PROFILES["linkedin"]
        self.assertEqual(profile["title_transform"], "specific_source_observation")
        self.assertEqual(profile["intro_style"], "concrete_professional_tension")
        self.assertEqual(profile["sentence_pacing"], "natural_varied")
        self.assertEqual(profile["signposts"], [])
        self.assertIn("trade-off", " ".join(profile["editorial_guidance"]))

    def test_humanize_returns_style_guidance_as_advisory_metadata(self):
        result = humanize_content(
            "A customer identity candidate must be reviewed before a merge.",
            platform="linkedin",
        )
        self.assertEqual(result["platform"], "linkedin")
        self.assertEqual(
            result["style_guidance"]["profile"]["intro_style"],
            "concrete_professional_tension",
        )
        self.assertIn("advisory metadata", result["style_guidance"]["note"])


if __name__ == "__main__":
    unittest.main()
