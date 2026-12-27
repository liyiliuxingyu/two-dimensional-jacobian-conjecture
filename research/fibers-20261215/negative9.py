"""Negative control: change just one nonzero row coefficient in memory on disk."""
from pathlib import Path
from tempfile import TemporaryDirectory
from verify_rows9 import HERE, ALPHABET, verify


def test():
    verify(6)
    data = bytearray((HERE/"power6.rows").read_bytes())
    i = next(j for j, c in enumerate(data) if chr(c) in ALPHABET[1:])
    data[i] = ord("0")
    with TemporaryDirectory() as directory:
        path = Path(directory)/"fault.rows"
        path.write_bytes(data)
        try:
            verify(6, path)
        except AssertionError as exc:
            assert exc.args and exc.args[0][0] == 6
            print("Negative control: rejected zeroed coefficient at byte", i)
        else:
            raise AssertionError("Corrupted certificate was accepted")


if __name__ == "__main__":
    test()
