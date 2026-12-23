import argparse
import csv
import hashlib
import json
import os
from datetime import datetime, timezone
def sha256_of(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()
def describe_file(path, root):
    info = {
        "path": os.path.relpath(path, root).replace(os.sep, "/"),
        "bytes": os.path.getsize(path),
        "sha256": sha256_of(path),
    }
    if path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, [])
            info["columns"] = header
            info["rows"] = sum(1 for _ in reader)
    return info
def build_manifest(data_dir, name, source, license_name, collected_on, period="", unit="", version="1"):
    files = []
    for dirpath, dirnames, filenames in os.walk(data_dir):
        dirnames.sort()
        for filename in sorted(filenames):
            files.append(describe_file(os.path.join(dirpath, filename), data_dir))
    return {
        "name": name,
        "version": version,
        "source": source,
        "license": license_name,
        "collected_on": collected_on,
        "period": period,
        "sample_unit": unit,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": files,
    }
def main(argv=None):
    parser = argparse.ArgumentParser(description="Tạo manifest dataset kèm checksum")
    parser.add_argument("data_dir")
    parser.add_argument("--name", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--license", dest="license_name", required=True)
    parser.add_argument("--collected-on", required=True)
    parser.add_argument("--period", default="")
    parser.add_argument("--unit", default="")
    parser.add_argument("--version", default="1")
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    result = build_manifest(args.data_dir, args.name, args.source, args.license_name, args.collected_on, args.period, args.unit, args.version)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print("đã ghi", args.out, "với", len(result["files"]), "file")
if __name__ == "__main__":
    main()
