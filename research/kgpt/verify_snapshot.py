"""Validate publication snapshot SHA-256 without accessing any private repository."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = Path(__file__).with_name("PUBLIC_SOURCE_SNAPSHOT.json")


def main():
    record = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert record.get("schema_version") == 1
    for item in record["files"]:
        path = ROOT / item["public_path"]
        assert path.is_file(), path
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest == item["sha256"], f"Digest mismatch for {path}"
    print(f"Validated {len(record['files'])} published source digests")


if __name__ == "__main__":
    main()
