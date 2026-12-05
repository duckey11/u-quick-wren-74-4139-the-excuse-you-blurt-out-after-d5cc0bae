# makefun anchor 5119af1a342ca5f27370ca642440883f0f0a4162 round 34561581
"""Write one excuse line to /output/entry.txt (stdlib only, deterministic)."""

import os

LINE = "Good news: replication lag is zero. The replica deleted everything 40 milliseconds after I did."

OUT_PATH = "/output/entry.txt"


def main():
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() != "", "line must not be only whitespace"
    assert LINE == LINE.strip(), "line must not have leading/trailing spaces"

    parent = os.path.dirname(OUT_PATH)
    if not os.path.isdir(parent):
        os.makedirs(parent, mode=0o755, exist_ok=True)

    data = (LINE + "\n").encode("utf-8")
    assert data.decode("utf-8") == LINE + "\n", "round-trip UTF-8 check"
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, "rb") as f:
        assert f.read() == data, "written bytes must match"


if __name__ == "__main__":
    main()
