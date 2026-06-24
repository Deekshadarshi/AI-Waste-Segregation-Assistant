import os
import unittest
from unittest.mock import patch

import gemini_helper


class GeminiHelperTests(unittest.TestCase):
    def test_falls_back_to_local_classification_when_api_is_unavailable(self):
        with patch.dict(os.environ, {"GEMINI_API_KEY": ""}, clear=False):
            with patch("gemini_helper.client", None):
                result = gemini_helper.classify_unknown_item("banana peel")

        self.assertIn("Wet Waste", result)
        self.assertIn("composting", result.lower())


if __name__ == "__main__":
    unittest.main()