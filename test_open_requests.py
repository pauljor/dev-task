import csv
import os
import tempfile
import unittest

import open_requests as m


def fake_get(pages):
    """Build a get(path) from {path: (status, body)}; records requested paths."""
    calls = []

    def get(path):
        calls.append(path)
        return pages.get(path, (404, {}))

    get.calls = calls
    return get


class PaginationTests(unittest.TestCase):
    def test_follows_next_until_null(self):
        spy = fake_get(m.MOCK_API)
        m.collect_open(spy)
        self.assertEqual(spy.calls, ["/requests", "/requests?page=2"])

    def test_mock_get_status_and_json(self):
        status, body = m.mock_get("/requests")
        self.assertEqual(status, 200)
        self.assertEqual(body["next"], "/requests?page=2")
        status, body = m.mock_get("/requests?page=2")
        self.assertEqual((status, body["next"]), (200, None))
        self.assertEqual(m.mock_get("/nope"), (404, {}))


class FilterTests(unittest.TestCase):
    def run_items(self, items):
        pages = {"/requests": (200, {"items": items, "next": None})}
        return m.collect_open(fake_get(pages))

    def test_keeps_only_exact_open(self):
        rows = self.run_items([
            {"id": "A", "title": "a", "status": "open"},
            {"id": "B", "title": "b", "status": "Open"},
            {"id": "C", "title": "c", "status": "closed"},
            {"id": "D", "title": "d", "status": "open "},
        ])
        self.assertEqual([r["id"] for r in rows], ["A"])

    def test_first_open_wins_and_order_kept(self):
        rows = self.run_items([
            {"id": "X", "title": "closed first", "status": "closed"},
            {"id": "Z", "title": "z", "status": "open"},
            {"id": "X", "title": "first open", "status": "open"},
            {"id": "X", "title": "second open", "status": "open"},
            {"id": "Z", "title": "z again", "status": "open"},
        ])
        self.assertEqual(rows, [
            {"id": "Z", "title": "z"},
            {"id": "X", "title": "first open"},
        ])


class CsvTests(unittest.TestCase):
    def test_header_rows_and_comma_quoting(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "out.csv")
            m.write_csv([{"id": "R1", "title": "Check meter"},
                         {"id": "R3", "title": "Review pump, then log"}], path)
            with open(path, newline="", encoding="utf-8") as f:
                text = f.read()
            self.assertEqual(
                text, 'id,title\nR1,Check meter\nR3,"Review pump, then log"\n')
            with open(path, newline="", encoding="utf-8") as f:
                self.assertEqual(list(csv.reader(f))[2][1], "Review pump, then log")


class ErrorTests(unittest.TestCase):
    def test_collect_raises_pageerror_with_path_and_status(self):
        pages = dict(m.MOCK_API)
        pages["/requests?page=2"] = (503, {})
        with self.assertRaises(m.PageError) as ctx:
            m.collect_open(fake_get(pages))
        self.assertEqual(ctx.exception.path, "/requests?page=2")
        self.assertEqual(ctx.exception.status, 503)


if __name__ == "__main__":
    unittest.main()
