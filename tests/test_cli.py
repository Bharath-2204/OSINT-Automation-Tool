import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch

import requests

from main import main
from utils import LookupError, get_json


class CliTests(unittest.TestCase):
    def run_json(self, module, target):
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["--target", target, "--modules", module, "--json"])
        return code, json.loads(output.getvalue())[0]

    def test_failed_exiftool_is_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            image = Path(directory) / "-fixture.jpg"
            image.touch()
            with patch("metadata.subprocess.run", return_value=Mock(returncode=1)) as run:
                code, result = self.run_json("metadata", str(image))
        self.assertEqual(code, 1)
        self.assertEqual(result["status"], "error")
        self.assertEqual(run.call_args.args[0], ["exiftool", str(image.resolve())])

    def test_empty_exiftool_output(self):
        with tempfile.NamedTemporaryFile() as image:
            with patch("metadata.subprocess.run", return_value=Mock(returncode=0, stdout="")):
                code, result = self.run_json("metadata", image.name)
        self.assertEqual(code, 0)
        self.assertEqual(result["status"], "empty")

    @patch.dict("os.environ", {"VT_API_KEY": "fixture"})
    @patch("reputation.get_json", return_value={"data": {"attributes": {"last_analysis_stats": {}}}})
    def test_reputation_routes_domains_and_ip_addresses(self, get):
        for value, resource in (
            ("EXAMPLE.COM.", "domains/example.com"),
            ("192.0.2.1", "ip_addresses/192.0.2.1"),
            ("2001:db8::1", "ip_addresses/2001:db8::1"),
        ):
            with self.subTest(value=value):
                code, result = self.run_json("reputation", value)
                self.assertEqual(code, 0)
                self.assertEqual(result["status"], "ok")
                self.assertTrue(get.call_args.args[1].endswith(resource))

    @patch.dict("os.environ", {"ENZOIC_API_KEY": "fixture", "ENZOIC_API_SECRET": "fixture"})
    @patch("breach.get_json")
    def test_breach_has_no_date_cutoff_and_omits_sensitive_fields(self, get):
        get.return_value = [{"count": 0, "exposures": []}]
        code, result = self.run_json("breach", "person@example.com")
        self.assertEqual((code, result["status"]), (0, "empty"))
        self.assertEqual(set(get.call_args.kwargs["params"]), {"usernames", "includeExposureDetails"})
        self.assertEqual(len(get.call_args.kwargs["params"]["usernames"]), 64)

        get.return_value = [{"count": 1, "exposures": [{"title": "Fixture", "password": "hidden"}]}]
        code, result = self.run_json("breach", "person@example.com")
        self.assertEqual((code, result["status"]), (0, "ok"))
        self.assertNotIn("hidden", json.dumps(result))

    @patch("domain.subprocess.run", side_effect=FileNotFoundError)
    @patch("domain.whois.whois", side_effect=OSError)
    @patch("domain.dns.resolver.resolve", return_value=[Mock(**{"to_text.return_value": "192.0.2.1"})])
    def test_domain_keeps_successful_results_during_partial_failure(self, dns, whois, amass):
        code, result = self.run_json("domain", "example.com")
        self.assertEqual((code, result["status"]), (1, "partial"))
        self.assertEqual(result["data"]["a_records"], ["192.0.2.1"])

    @patch("utils.requests.get", side_effect=requests.Timeout("secret request details"))
    def test_timeout_does_not_expose_request(self, get):
        with self.assertRaisesRegex(LookupError, "^Provider request timed out"):
            get_json("Provider", "https://example.com")
        self.assertEqual(get.call_args.kwargs["timeout"], (5, 15))
