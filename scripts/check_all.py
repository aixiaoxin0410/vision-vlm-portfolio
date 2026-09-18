"""Run the lightweight behavioral tests for each project in isolation."""

from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    for project in ("annotation", "trajectory", "eye-tracking"):
        suite = root / "projects" / project / "tests"
        if not list(suite.glob("test_*.py")):
            raise SystemExit(f"Missing test suite: {suite}")
        print(f"\n== {project} ==", flush=True)
        subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", str(suite), "-v"],
            cwd=root,
            check=True,
        )


if __name__ == "__main__":
    main()
