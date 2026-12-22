from pathlib import Path
import sys
import tempfile
from unittest import mock
import unittest

sys.path.insert(0, "/home/rich/scripts")
import summarize


class HermesclicFallbackTests(unittest.TestCase):
    def test_paper_summary_keeps_a_clickable_original_source(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            pending = Path(temp_dir) / "pending"
            with mock.patch.object(summarize, "PENDING_DIR", str(pending)):
                output = summarize.save_summary(
                    "paper.md",
                    "## Summary\nA concise research summary.",
                    "paper",
                    "gpt-6-luna",
                    source_url="https://arxiv.org/abs/2612.00001",
                )
            text = Path(output).read_text()

        self.assertIn("## Original Paper Reference", text)
        self.assertIn("[Original paper](https://arxiv.org/abs/2612.00001)", text)

    def test_cli_fallback_omits_unsupported_custom_source(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            cli = Path(temp_dir) / "fake-hermes"
            cli.write_text(
                "#!/usr/bin/env python3\n"
                "import sys\n"
                "if '--source' in sys.argv:\n"
                "    print(\"Gateway does not support source\")\n"
                "    raise SystemExit(2)\n"
                "print('## Summary\\nRecovered summary')\n"
            )
            cli.chmod(0o755)
            content, ok, model = summarize._try_endpoint(
                "summarize this paper",
                {
                    "type": "hermes_cli",
                    "command": str(cli),
                    "model": "test-model",
                    "timeout": 5,
                },
            )

        self.assertTrue(ok)
        self.assertEqual(model, "test-model")
        self.assertIn("Recovered summary", content)


if __name__ == "__main__":
    unittest.main()
