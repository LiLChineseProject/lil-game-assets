"""Write a SHA-256 inventory for the public game-mode assets."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "manifest.json"


def main() -> None:
    entries = []
    for path in sorted(ASSETS.rglob("*")):
        if not path.is_file():
            continue
        contents = path.read_bytes()
        entries.append({
            "path": path.relative_to(ROOT).as_posix(),
            "bytes": len(contents),
            "sha256": hashlib.sha256(contents).hexdigest(),
        })
    OUTPUT.write_text(json.dumps({
        "count": len(entries),
        "total_bytes": sum(entry["bytes"] for entry in entries),
        "files": entries,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(entries)} files; {sum(entry['bytes'] for entry in entries)} bytes")


if __name__ == "__main__":
    main()
