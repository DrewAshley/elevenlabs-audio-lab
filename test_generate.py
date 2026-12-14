import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import tempfile
import json
import generate

class Lab(unittest.TestCase):
    def test_request_structure(self):
        r = generate.build_request("voice/id", "Hello", "model", "fake-key")
        self.assertIn("voice%2Fid?output_format=mp3_44100_128", r.full_url)
        self.assertEqual(r.get_method(), "POST")
        self.assertEqual(json.loads(r.data)["text"], "Hello")
        self.assertEqual(r.get_header("Xi-api-key"), "fake-key")
    @patch("generate.urlopen")
    def test_dry_no_network(self, opener):
        self.assertEqual(generate.main(["--voice-id", "demo"]), 0)
        opener.assert_not_called()
    @patch("generate.urlopen")
    @patch.dict("os.environ", {"ELEVENLABS_API_KEY": "test"})
    def test_mock_live(self, opener):
        response = MagicMock()
        response.headers.get_content_type.return_value = "audio/mpeg"
        response.read.return_value = b"mock bytes"
        opener.return_value.__enter__.return_value = response
        with tempfile.TemporaryDirectory() as d:
            output = Path(d)/"out.mp3"
            self.assertEqual(generate.main(["--voice-id","demo","--live","--confirm-rights","--output",str(output)]),0)
            self.assertEqual(output.read_bytes(), b"mock bytes")
    @patch("generate.urlopen")
    def test_rights_gate(self, opener):
        with self.assertRaises(SystemExit):
            generate.main(["--voice-id","demo","--live"])
        opener.assert_not_called()
if __name__ == "__main__":
    unittest.main()
