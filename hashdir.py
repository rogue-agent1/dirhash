#!/usr/bin/env python3
"""Hash all files in a directory tree for integrity checking."""
import os, hashlib, argparse, json
def hash_file(p, algo):
    h = hashlib.new(algo)
    with open(p, "rb") as f:
        while c := f.read(8192): h.update(c)
    return h.hexdigest()
def main():
    p = argparse.ArgumentParser(); p.add_argument("dir", default="."); p.add_argument("-a", "--algo", default="sha256")
    p.add_argument("--json", action="store_true", dest="js"); p.add_argument("--verify", help="Verify against saved manifest")
    a = p.parse_args()
    if a.verify:
        manifest = json.load(open(a.verify)); ok = fail = 0
        for fp, expected in manifest.items():
            actual = hash_file(fp, a.algo) if os.path.exists(fp) else "MISSING"
            if actual == expected: ok += 1
            else: print(f"FAIL {fp}"); fail += 1
        print(f"{ok} ok, {fail} failed")
    else:
        results = {}
        for root, _, files in os.walk(a.dir):
            for f in sorted(files):
                fp = os.path.join(root, f); h = hash_file(fp, a.algo)
                results[fp] = h
                if not a.js: print(f"{h}  {fp}")
        if a.js: print(json.dumps(results, indent=2))
if __name__ == "__main__": main()
