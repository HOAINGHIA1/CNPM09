import argparse
import json
import socket
import sys
from datetime import datetime, timezone
TARGETS = [("1.1.1.1", 443), ("8.8.8.8", 53), ("github.com", 443), ("api.openai.com", 443), ("api.anthropic.com", 443)]
def try_connect(host, port, timeout):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return {"host": host, "port": port, "reachable": True, "detail": "kết nối được"}
    except OSError as e:
        return {"host": host, "port": port, "reachable": False, "detail": type(e).__name__}
def main():
    parser = argparse.ArgumentParser(description="Thử kết nối ra Internet từ trong container để lưu bằng chứng")
    parser.add_argument("--timeout", type=float, default=3.0)
    parser.add_argument("--out", default="")
    args = parser.parse_args()
    results = [try_connect(h, p, args.timeout) for h, p in TARGETS]
    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "all_blocked": not any(r["reachable"] for r in results),
        "results": results,
    }
    text = json.dumps(report, ensure_ascii=False, indent=2)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    sys.exit(0 if report["all_blocked"] else 1)
if __name__ == "__main__":
    main()
