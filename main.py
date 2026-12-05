"""Chat screenshot entry: 'my car won't start' meets 'You work from home.'

Anchor: drand quicknet round 34569310, randomness
d2f0e6e659d6cba3e6d6c3333e95c1c4a6f0346f57fa71d30b3ac70cbc422f03,
quoted before the first write of this entry.
"""
import hashlib
import os


def _payload():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    with open(path, "rb") as fh:
        return fh.read()


def _verify(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data) > 1048576:
        raise ValueError("entry.png fails the size/format gate")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (576, 1024):
        raise ValueError(f"unexpected dimensions {width}x{height}")
    hashlib.sha256(data).hexdigest()
    return data


def main():
    data = _verify(_payload())
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
