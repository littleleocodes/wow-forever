"""The Hunter's Mark note (2026-12-09, the Delegator's answer on R35: push with a note, fix as stage D's first item). Our simulator patch
models the mark at +60 ranged attack power (rank 3's aura, raidsim/patches/forever/edits.json); on client 71309 rank 4 gives +90. The size
is measured once by mark_size_1209.py (each hunter pick in the page setting and its True Pre-BiS set, with +30 ranged attack power on the
hunter, 10,000 fights, seed 1; record mark-size-1209.json). stage_e_texts_1208.py and the one-off apply below call texts().

    python _reference/data/deep-runs/r1209/mark_note_1209.py --apply   # writes the lines into raidsim/page-texts.json"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[1]
HEAD = "Hunter's Mark is modelled at +60 ranged attack power; the game's rank 4 gives +90 since client 71309."


def texts():
    """({"hunter|<spec>": changed line}, {"hunter": class note})."""
    m = json.load(open(HERE / "mark-size-1209.json", encoding="utf-8"))
    after = {k: v["page"] * (1 + v["gain"]) for k, v in m.items()}
    mm, sv = after.get("hunter|Marksmanship"), after.get("hunter|Survival")
    swap = (mm and sv and (mm > sv) != (m["hunter|Marksmanship"]["page"] > m["hunter|Survival"]["page"]))
    swap_txt = (f" With it, Marksmanship (about {mm:.0f}) would read above Survival (about {sv:.0f}): the two swap places; the order "
                "here stays until the re-race.") if swap else ""
    pages = {}
    for k, v in m.items():
        pages[k] = (f"{HEAD} This build reads about {v['gain']:.1%} low (measured once: the page setting with +30 ranged attack power on "
                    f"you, 10,000 fights, seed 1, {v['seed1_as']:.0f} to {v['seed1_rank4']:.0f}); the hunter numbers are re-raced next."
                    + (swap_txt if k in ("hunter|Marksmanship", "hunter|Survival") else ""))
    rng = [v["gain"] for k, v in m.items() if k in ("hunter|Marksmanship", "hunter|Beast Mastery", "hunter|Hybrid Beast Mastery/Marksmanship")]
    mel = [v["gain"] for k, v in m.items() if k in ("hunter|Survival", "hunter|Hybrid Beast Mastery/Survival")]
    rr = f"{min(rng):.1%}" if f"{min(rng):.1%}" == f"{max(rng):.1%}" else f"{min(rng):.1%}-{max(rng):.1%}"
    note = (f"{HEAD} The hunter numbers here are low by about {rr} for the ranged builds (Marksmanship, Beast "
            f"Mastery, Beast-Marks) and about {max(mel):.1%} for the melee ones (Survival, Beast-Survival), measured once (+30 ranged "
            "attack power on the hunter, the page setting, 10,000 fights, seed 1); re-raced next." + swap_txt
            + " No hunter row crosses a tier line with it.")
    return pages, {"hunter": note}


def apply():
    p = DATA / "raidsim" / "page-texts.json"
    d = json.loads(p.read_bytes().decode("utf-8"))
    pages, notes = texts()
    for k, line in pages.items():
        ch = d["pages"].setdefault(k, {}).setdefault("changed", [])
        ch[:] = [x for x in ch if not x.startswith(HEAD)] + [line]
    d["class_notes"] = notes
    p.write_bytes((json.dumps(d, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
    print("page-texts.json:", len(pages), "hunter pages, class note")


if __name__ == "__main__":
    if "--apply" in sys.argv:
        apply()
    else:
        pg, cn = texts()
        print(json.dumps({"pages": pg, "class_notes": cn}, indent=1, ensure_ascii=False))
