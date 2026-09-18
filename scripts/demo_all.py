"""Regenerate all CPU demo figures without network access or model downloads."""

from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    for project in ("trajectory", "annotation", "eye-tracking"):
        print(f"\n== Reproduce {project} ==", flush=True)
        subprocess.run(
            [sys.executable, str(root / "projects" / project / "demo.py")],
            cwd=root,
            check=True,
        )
    subprocess.run(
        [sys.executable, str(root / "scripts" / "make_cover.py")], cwd=root, check=True
    )
    print("\nDone. Open README.md to inspect the generated figures.")


if __name__ == "__main__":
    main()
