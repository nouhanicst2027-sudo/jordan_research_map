"""Tests for BIT-05. The HTTP server is test-only, not the project's API."""
import copy
import json
import os
from pathlib import Path
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data_client import DataClient, DataError, validate_response

class DashboardDataTests(unittest.TestCase):
    def setUp(self):
        self.client = DataClient("fixtures")
        self.k1, self.k2 = self.client.publications(2023, 2024)

    def test_fixture_values(self):
        self.assertEqual(self.client.fixture_period(), (2023, 2024))
        self.assertEqual(self.k1["total_works"], 5)
        self.assertEqual([r["work_count"] for r in self.k1["items"]], [2, 3])
        self.assertEqual([(r["sector"], r["work_count"], r["percentage"]) for r in self.k2["items"]],
                         [("S03", 2, 40), ("S04", 2, 40), ("UNCLASSIFIED", 1, 20)])

    def test_invalid_years(self):
        for start, end in [(2024, 2023), (2015, 2024), (2023, 2027), (2023, 2023)]:
            with self.subTest(start=start, end=end), self.assertRaises(DataError):
                self.client.publications(start, end)

    def test_bad_percentage(self):
        doc = copy.deepcopy(self.k2)
        doc["items"][2]["percentage"] = 0
        with self.assertRaises(DataError):
            validate_response(doc, "K2", 2023, 2024)

    def test_missing_year_is_not_inserted(self):
        doc = {"publication_year_from":2022, "publication_year_to":2024,
               "total_works":5, "items":[{"publication_year":2022,"work_count":2},
                                         {"publication_year":2024,"work_count":3}]}
        self.assertEqual(validate_response(doc, "K1", 2022, 2024), doc)
        self.assertNotIn(2023, [r["publication_year"] for r in doc["items"]])

    def test_empty_response(self):
        empty = {"publication_year_from":2023,"publication_year_to":2024,"total_works":0,"items":[]}
        for kpi in ("K1","K2"):
            self.assertEqual(validate_response(empty, kpi, 2023, 2024), empty)

    def test_inconsistent_response(self):
        doc = copy.deepcopy(self.k1)
        doc["total_works"] = 6
        with self.assertRaises(DataError):
            validate_response(doc, "K1", 2023, 2024)

    def test_other_is_separate_from_unclassified(self):
        doc = copy.deepcopy(self.k2)
        doc["items"][0]["sector"] = "OTHER"
        self.assertEqual(validate_response(doc, "K2", 2023, 2024), doc)

    def test_http_mode_with_identical_contract(self):
        k1,k2 = self.k1,self.k2
        calls=[]
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                path = urlsplit(self.path)
                calls.append((path.path, parse_qs(path.query)))
                if path.path == "/analytics/publications-by-year":
                    doc=k1
                elif path.path == "/analytics/publications-by-sector":
                    doc=k2
                else:
                    self.send_error(404)
                    return
                body=json.dumps(doc).encode()
                self.send_response(200)
                self.send_header("Content-Type","application/json")
                self.send_header("Content-Length",str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            def log_message(self,*_):
                pass
        with ThreadingHTTPServer(("127.0.0.1",0),Handler) as server:
            thread=threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with patch.dict(os.environ, {"DATA_SOURCE":"api", "API_BASE_URL":f"http://127.0.0.1:{server.server_port}"}):
                    self.assertEqual(DataClient().publications(2023,2024), (k1,k2))
                self.assertEqual(calls, [
                    ("/analytics/publications-by-year", {"year_from":["2023"],"year_to":["2024"]}),
                    ("/analytics/publications-by-sector", {"year_from":["2023"],"year_to":["2024"]}),
                ])
            finally:
                server.shutdown()
                thread.join()

    def test_unavailable_api_has_no_fallback(self):
        with patch("data_client.urlopen", side_effect=OSError("offline")):
            with self.assertRaises(DataError):
                DataClient("api").publications(2023,2024)

if __name__ == "__main__":
    unittest.main()
