"""R4 step 1's second table (2026-12-10): the 71346 text alone (paladin, rogue, hunter, warlock leveling picks), the text with the pet cut
(hunter, warlock), and the duel lab's moves at the cut. Reads deep-runs/r1210/r4/*.json. Read-only."""
import json, pathlib
O = pathlib.Path(__file__).resolve().parent / "r4"
L = ["20", "30", "40", "50", "60"]
J = lambda n: json.load(open(O / f"{n}.json", encoding="utf-8"))


def table(title, before, after):
    print(title)
    for s in (1, 2):
        a, b = J(before.format(s=s))["picks"], J(after.format(s=s))["picks"]
        for k in sorted(a):
            x, y = a[k]["weighted"], b[k]["weighted"]
            lv = " ".join(f"{(b[k]['levels'][l] / a[k]['levels'][l] - 1) * 100:+.1f}" for l in L)
            print(f"  s{s} {k:42s} {x:7.3f} -> {y:7.3f} ({(y / x - 1) * 100:+.2f}%)  by level {lv}")
        for name, d in (("before", a), ("after", b)):
            for c in sorted({k.split('/')[0] for k in d}):
                order = sorted((v["weighted"], k.split("/", 1)[1]) for k, v in d.items() if k.startswith(c + "/"))
                print(f"     order {name} s{s} {c}: " + " < ".join(f"{n} {t:.2f}" for t, n in order))


table("71346 text alone, paladin and rogue (cut 0):", "base71309-pr-s{s}", "text71346-pr-s{s}")
table("71346 text alone, hunter and warlock (cut 0):", "knob0-s{s}", "text71346-hw-s{s}")
table("71346 text with the cut at 0.17, hunter and warlock, against 71309 text at cut 0:", "knob0-s{s}", "both-hw-s{s}")
print("Duel lab, cut 0 -> 0.17 (400 duels a matchup, common random numbers): win share against the field, J = win + 0.25 x margin")
for s in (1, 2):
    a, b = J(f"duel-cut0-s{s}")["sides"], J(f"duel-cut17-s{s}")["sides"]
    for k in a:
        x, y = a[k], b[k]
        moved = ", ".join(f"{c} {x['by'][c][0]:.2f}->{y['by'][c][0]:.2f}" for c in x["by"] if abs(y["by"][c][0] - x["by"][c][0]) >= 0.03)
        print(f"  s{s} {k:28s} win {x['win']:.3f} -> {y['win']:.3f} ({(y['win'] - x['win']) * 100:+.1f} pts), J {x['J']:.3f} -> {y['J']:.3f}"
              + (f"; matchups moving 3+ pts: {moved}" if moved else ""))
