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

    def test_create_client_returns_none_when_gemini_imports_fail(self):
        with patch("gemini_helper._import_gemini_client", side_effect=ImportError("missing package")):
            client = gemini_helper._create_client("test-key")

        self.assertIsNone(client)


if __name__ == "__main__":
    unittest.main()