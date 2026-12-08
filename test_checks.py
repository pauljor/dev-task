"""The two submission checks: expected CSV, and page 2 returning HTTP 503."""
import contextlib
import io
import os
import tempfile
import unittest

import open_requests as m

EXPECTED = 'id,title\nR1,Check meter\nR3,"Review pump, then log"\n'


def get_with_page2_503(path):
    if path == "/requests?page=2":
        return 503, {}
    return m.mock_get(path)


def run_main(get, out_path):
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        code = m.main(get=get, out_path=out_path)
    return code, err.getvalue()


class CheckTests(unittest.TestCase):
    def test_expected_csv(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "open_requests.csv")
            code, _ = run_main(m.mock_get, out)
            self.assertEqual(code, 0)
            with open(out, newline="", encoding="utf-8") as f:
                self.assertEqual(f.read(), EXPECTED)

    def test_page2_503_reports_and_exits_nonzero(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "open_requests.csv")
            code, err = run_main(get_with_page2_503, out)
            self.assertNotEqual(code, 0)
            self.assertIn("/requests?page=2", err)
            self.assertIn("503", err)
            self.assertFalse(os.path.exists(out))

    def test_page2_503_leaves_existing_csv_untouched(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "open_requests.csv")
            old = b"id,title\r\nOLD,previous run\r\n"
            with open(out, "wb") as f:
                f.write(old)
            code, _ = run_main(get_with_page2_503, out)
            self.assertNotEqual(code, 0)
            with open(out, "rb") as f:
                self.assertEqual(f.read(), old)


if __name__ == "__main__":
    unittest.main()
