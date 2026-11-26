"""Check the entry twice, keeping all temporary output in this repository."""

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


def verify() -> tuple[int, str]:
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(prefix=".verify-", dir=root) as temporary:
        outputs = []
        for name in ("first", "second"):
            destination = Path(temporary) / name
            result = subprocess.run(
                [sys.executable, "-B", str(root / "main.py"),
                 "--output-dir", str(destination)],
                cwd=root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=10,
                check=False,
            )
            if result.returncode != 0:
                raise ValueError(f"main.py exited {result.returncode}: {result.stderr.strip()}")
            outputs.append((destination / "entry.txt").read_bytes())

        if outputs[0] != outputs[1]:
            raise ValueError("the two outputs differ")
        entry = outputs[0].decode("utf-8", errors="strict")
        count = len(entry)
        digest = hashlib.sha256(outputs[0]).hexdigest()
        if not 1 <= count <= 1000:
            raise ValueError(f"characters={count}; sha256={digest}; expected 1–1000 characters")
        if not entry.strip():
            raise ValueError(f"characters={count}; sha256={digest}; text is only whitespace")
        return count, digest


def main() -> int:
    try:
        count, digest = verify()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"FAIL | {error}")
        return 1
    print(f"PASS | characters={count} | sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
