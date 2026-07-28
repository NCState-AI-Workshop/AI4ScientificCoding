import unittest
from pathlib import Path


class NotebookConfigTests(unittest.TestCase):
    def test_marimo_has_edit_model(self):
        startup_script = (
            Path(__file__).parents[2]
            / "cline-vscode-integration"
            / "start-code-server.sh"
        ).read_text()

        self.assertIn(
            'edit_model = "jetstream/gpt-oss-120b"',
            startup_script,
        )


if __name__ == "__main__":
    unittest.main()
