"""The tank pages' consumables in tank value (2026-12-12 night, the Delegator: "then the tank-value mode (the Health group, Greater
Stoneshield)"). For the three tank sections (Protection warrior, Protection paladin, the bear), one at a time: each item of the pushed
set taken away, and the candidates: Elixir of Greater Fortitude and Elixir of the Phalanx for Lesser Fortitude, the Phalanx for Greater
Defense, Greater Stoneshield Potion for the set's potion, and a stone for an empty weapon field that its weapon takes (no stone for the
bear: forms do not swing the weapon). cons_measure_1211.py --tank: the raid-tank profile's value (threat and damage taken), page setting,
the True Pre-BiS tank list set as pushed, 12,000 fights on seeds 1 and 2. Log cons-tank-queue-1211.log.
    python -u _reference/data/deep-runs/r1211/cons_tank_queue_1211.py"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cons_queue_1211 as Q  # noqa: E402

LOG = HERE / "cons-tank-queue-1211.log"
TANKS = [("warrior", "Protection"), ("paladin", "Protection"), ("druid", "Feral Combat")]


def say(line):
    import datetime
    line = f"{datetime.datetime.now():%Y-%m-%d %H:%M} {line}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def candidates(cls, cons, items):
    c = []
    el = cons.get("elixirIds") or []
    if 3825 in el:
        c.append({"label": "Elixir of Greater Fortitude for Elixir of Lesser Fortitude", "drop": ["elixirIds:3825"], "add": {"elixirIds": [250335]}})
        c.append({"label": "Elixir of the Phalanx for Elixir of Lesser Fortitude", "drop": ["elixirIds:3825"], "add": {"elixirIds": [250329]}})
    if 13445 in el:
        c.append({"label": "Elixir of the Phalanx for Elixir of Greater Defense", "drop": ["elixirIds:13445"], "add": {"elixirIds": [250329]}})
    if cons.get("potId") != 13455:
        c.append({"label": f"Greater Stoneshield Potion for {Q.CONS.get(cons.get('potId'), {}).get('name', 'the potion')}",
                  "set": {"potId": 13455}})
    if cls != "druid":
        mh = items[14] if len(items) > 14 else {}
        if not cons.get("mhImbueId"):
            for sid, nm in ((12404, "Dense Sharpening Stone"), (12643, "Dense Weightstone")):
                if Q.fits(sid, mh):
                    c.append({"label": f"{nm} added (main hand)", "set": {"mhImbueId": sid}})
    return c


def main():
    T = json.loads((HERE.parent / "m1208" / "pick-table-1201.json").read_text(encoding="utf-8"))["table"]
    specs = json.loads(Q.origin("_reference/data/raidsim/specs.json"))
    for cls, spec in TANKS:
        key = f"{cls}|{spec} (tank)"
        rec = HERE / f"cons-measure-{cls}-{Q.SM.slug(spec)}-tank-1211.json"
        if rec.exists():
            say(f"{key}: record exists, skipped")
            continue
        pk = T[key]["pick"]
        cons = specs[cls][pk["entry"]].get("consumables") or {}
        items = json.loads(Q.origin(pk["set"]))["items"]
        cands = candidates(cls, cons, items)
        cf = HERE / "cons-cand" / f"{cls}-{Q.SM.slug(spec)}-tank.json"
        cf.write_text(json.dumps(cands, indent=1) + "\n", encoding="utf-8")
        say(f"{key} ({pk['entry']}): {len(cands)} candidates")
        p = subprocess.run([sys.executable, "-u", str(HERE / "cons_measure_1211.py"), cls, spec, "--tank", "--cand", str(cf)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(Q.ROOT))
        if p.returncode:
            say(f"{key}: FAILED {p.stderr[-800:]}")
            continue
        for ln in p.stdout.splitlines():
            say(f"{key}: {ln}")
    say("tank queue done")


if __name__ == "__main__":
    main()
