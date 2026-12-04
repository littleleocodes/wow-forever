"""The whole-database eligibility diff of a maker-free pause (the form of m1125/elig-pause9-diff-1130.json): two elig_pause_1130.py --out
files, before and after; every item whose eligible list kinds moved ("eligibility_moves": [id, name, before, after]) and every item whose
source kinds or list kinds moved ("kinds_moves": [id, before, after]). Usage: elig_diff_1130.py <before> <after> <out>"""
import json
import sys


def main():
    pre, post, out = sys.argv[1:4]
    a = json.load(open(pre, encoding="utf-8"))["rows"]
    b = json.load(open(post, encoding="utf-8"))["rows"]
    moves, kinds = [], []
    for k in sorted(set(a) | set(b), key=lambda x: int(x)):
        ra, rb = a.get(k) or {}, b.get(k) or {}
        if sorted(ra.get("eligible") or []) != sorted(rb.get("eligible") or []):
            moves.append([k, rb.get("name") or ra.get("name"), sorted(ra.get("eligible") or []), sorted(rb.get("eligible") or [])])
        if (ra.get("kinds"), ra.get("lists_of")) != (rb.get("kinds"), rb.get("lists_of")):
            kinds.append([k, ra.get("kinds"), rb.get("kinds")])
    json.dump({"eligibility_moves": moves, "kinds_moves": kinds}, open(out, "w", encoding="utf-8", newline="\n"), indent=1)
    print(f"eligibility moves {len(moves)}: {[m[0] + ' ' + str(m[1]) for m in moves][:20]}; kind or list changes {len(kinds)}", flush=True)


if __name__ == "__main__":
    main()
