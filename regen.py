#!/usr/bin/env python3
import json
import os
import time

GAMES = "games"

def main():
    files = []
    if os.path.isdir(GAMES):
        for n in sorted(os.listdir(GAMES), key=str.lower):
            if not n.lower().endswith(".zip"):
                continue
            p = os.path.join(GAMES, n)
            if os.path.isfile(p):
                files.append({"name": n, "size": os.path.getsize(p)})
    out = {"generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "files": files}
    with open("manifest.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"manifest.json: {len(files)} entries")

if __name__ == "__main__":
    main()
