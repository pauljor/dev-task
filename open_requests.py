"""Export open service requests from a paginated mock API to open_requests.csv."""
import csv
import sys

MOCK_API = {
    "/requests": (200, {
        "items": [
            {"id": "R1", "title": "Check meter", "status": "open"},
            {"id": "R2", "title": "Close ticket", "status": "closed"},
        ],
        "next": "/requests?page=2",
    }),
    "/requests?page=2": (200, {
        "items": [
            {"id": "R1", "title": "Updated title", "status": "open"},
            {"id": "R3", "title": "Review pump, then log", "status": "open"},
        ],
        "next": None,
    }),
}


def mock_get(path):
    """Local stand-in for GET <path>: returns (status, json)."""
    return MOCK_API.get(path, (404, {}))


class PageError(Exception):
    def __init__(self, path, status):
        super().__init__(f"GET {path} returned HTTP {status}")
        self.path = path
        self.status = status


def collect_open(get=mock_get, start="/requests"):
    """Walk the pages and return open records: first open id wins, first-seen order."""
    rows = []
    seen = set()
    path = start
    while path is not None:
        status, body = get(path)
        if status != 200:
            raise PageError(path, status)
        for item in body["items"]:
            if item["status"] == "open" and item["id"] not in seen:
                seen.add(item["id"])
                rows.append({"id": item["id"], "title": item["title"]})
        path = body["next"]
    return rows


def write_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "title"])
        for row in rows:
            writer.writerow([row["id"], row["title"]])


def main(get=mock_get, out_path="open_requests.csv"):
    try:
        rows = collect_open(get)
    except PageError as e:
        print(f"ERROR: GET {e.path} returned HTTP {e.status}", file=sys.stderr)
        return 1
    write_csv(rows, out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
