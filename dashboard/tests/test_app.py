"""Streamlit AppTest smoke test: page navigation and source selection."""
import os
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"

class DashboardAppTests(unittest.TestCase):
    def test_whole_number_count_axes(self):
        with patch.dict(os.environ, {"DATA_SOURCE":"fixtures"}):
            at=AppTest.from_file(str(APP), default_timeout=25).run()
            self.assertFalse(at.exception)
            charts=at.get("plotly_chart")
            self.assertEqual(len(charts),2)
            k1,k2=[json.loads(chart.proto.spec) for chart in charts]
            self.assertEqual(k1["data"][0]["x"],[2023,2024])
            self.assertEqual(k1["data"][0]["y"],[2,3])
            self.assertEqual(k2["data"][0]["x"],[2,2,1])
            for axis in (k1["layout"]["yaxis"],k2["layout"]["xaxis"]):
                self.assertEqual(axis["tickmode"],"linear")
                self.assertEqual(axis["dtick"],1)
                self.assertEqual(axis["tick0"],0)

    def test_pages_and_sources(self):
        with patch.dict(os.environ, {"DATA_SOURCE":"fixtures", "API_BASE_URL":"http://127.0.0.1:1"}):
            at=AppTest.from_file(str(APP), default_timeout=25).run()
            self.assertFalse(at.exception, list(at.exception))
            self.assertEqual(len(at.get("plotly_chart")),2)
            self.assertEqual(at.selectbox(key="fixture_start").value,2023)
            self.assertEqual(at.selectbox(key="fixture_end").value,2024)
            for title in at.radio(key="page").options:
                at.radio(key="page").set_value(title).run()
                self.assertFalse(at.exception,f"{title}: {list(at.exception)}")
                self.assertEqual(at.title[0].value,title)
                self.assertEqual(len(at.get("plotly_chart")), 2 if title=="النظرة العامة" else 1 if title=="القطاعات" else 0)
            at.radio(key="page").set_value("النظرة العامة").run()
            at.radio(key="data_source").set_value("api").run()
            self.assertFalse(at.exception, list(at.exception))
            self.assertTrue(at.error)
            self.assertEqual(len(at.get("plotly_chart")), 0)
            self.assertEqual(at.selectbox(key="api_start").value,2016)
            self.assertEqual(at.selectbox(key="api_end").value,2026)
            at.radio(key="data_source").set_value("fixtures").run()
            self.assertFalse(at.exception, list(at.exception))
            self.assertEqual(len(at.get("plotly_chart")),2)

if __name__ == "__main__":
    unittest.main()
