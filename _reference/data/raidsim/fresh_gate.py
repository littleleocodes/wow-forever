"""The freshness gate (2026-12-14, the Delegator's cleanup brief, item 1: "One command that runs every stale check we now have, and fails on
any"). Read-only; exit 1 on any problem, with one line per problem and a count per check. push_step_1214.sh runs it first and stops on
a failure. The checks:
  pages      raidsim/<class>/<entry>-page.json against its sets, the simulator commit and its raid rotation (page_setting.stale_entries)
  tiers      raidsim/page-tiers.json for every pick: build, row pin, each tier's set content (page_setting.stale_tiers)
  weights    the raid stat-value points (raidsim/addon-weights.json) and the tank weight files (characters/weights/<class>-tank[-easy].json):
             build, simulator pin, the set's content against the tier record and the disk (addon_values' set guards)
  cons       each pick's consumables record (deep-runs/r1211/cons-measure-<class>-<slug>[-tank]-1211.json): build, pin, and the set it
             was measured on (set_content_sha, the hunter's bag included) against the pick's True Pre-BiS set on disk
  upstream   every converted upstream rotation against a fresh conversion at the pin (deep-runs/r1211/upstream_fresh_1214.py: DIFFERS = 0)
  pushed     the pick table of origin/main's head is saved (deep-runs/r1211/pushed-picks/pick-table-<head>.json)
  lists      raidsim/gear_check.py --lists-final
  tree       with --commit C: the files the gate read are C's (no difference under the checked folders), so it judged what is pushed
  first      (stage D, 2026-12-14; on while deep-runs/d1214/snapshot.json is open) every list block's set and first choices as at D's start
  alts       (stage D; on once the snapshot exists) every shown list block has a D record raced against its set as it is now, so no 2nd
             or 3rd choice sits beside a Best it was not raced against (gear_tables reads only those)
  effects    (stage D; on once forever-gear-values.json carries item_effects) every exported point's set is the block's set on disk and
             its pin is the simulator's
Tests: raidsim/fresh_gate_tests.py (a fault of each kind is caught).
    python _reference/data/raidsim/fresh_gate.py [--commit C] [--skip lists,upstream]
"""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = DATA.parents[0].parent
R1211 = DATA / "deep-runs" / "r1211"
sys.path[:0] = [str(HERE), str(DATA), str(DATA / "characters")]
import page_setting as PS  # noqa: E402
import spec_modes as SM  # noqa: E402

PICK_TABLE = DATA / "deep-runs" / "m1125" / "pick-table-1201.json"
POINT_TIER = {"True Pre-BiS": "prebis", "Easy Pre-BiS": "dungeon"}
TANK_FILE = {"True Pre-BiS": "", "Easy Pre-BiS": "-easy"}
TREE_PATHS = ["_reference/data/raidsim", "_reference/data/characters/weights", "_reference/data/deep-runs/m1125/pick-table-1201.json",
              "_reference/data/deep-runs/r1211/pushed-picks", "_reference/data/deep-runs/d1214",
              "_reference/data/characters/addon/forever-gear-values.json"]


def pin_now():
    import setup as SETUP
    return SETUP.GAMES["forever"]["commit"][:9]


def load(p):
    return json.load(open(p, encoding="utf-8"))


def picks(table):
    """[(key, class, spec, tank, pick)] of a pick table."""
    out = []
    for key, row in sorted(table.items()):
        pk = row.get("pick") or {}
        if pk.get("build"):
            cls, spec = key.split("|")
            out.append((key, cls, spec, "(tank)" in key, pk))
    return out


def weights_problems(table, pt, aw, tank_weights, root=ROOT):
    """The raid points of addon-weights.json and the tank weight files against the tier record and the disk. tank_weights(cls, label)
    returns a tank weight file's record (None when missing)."""
    import addon_values as AV
    out = []
    for key, cls, spec, tank, pk in picks(table):
        row = (pt.get("rows") or {}).get(key)
        if not row or row.get("build") != pk["build"]:
            out.append(f"{key}: the tier record does not hold {pk['build']}")
            continue
        if tank:
            for label, tier in POINT_TIER.items():
                t = (row.get("tiers") or {}).get(tier)
                if not t or t.get("missing"):
                    continue
                pw = tank_weights(cls, label)
                if not pw:
                    out.append(f"{key} {label}: no tank weight file")
                    continue
                why = AV.tank_point_set_problem(pw, t, t.get("set"), root)
                if why:
                    out.append(f"{key} {label}: {why}")
                elif pw.get("pin") != row.get("pin") or pw.get("build") != pk["build"]:
                    out.append(f"{key} {label}: weights of {pw.get('build')} on {pw.get('pin')}, tier row {pk['build']} on {row.get('pin')}")
            continue
        a = (aw.get("rows") or {}).get(key)
        if not a or a.get("build") != pk["build"]:
            out.append(f"{key}: the stat-value record does not hold {pk['build']}")
            continue
        for label, p in sorted((a.get("points") or {}).items()):
            t = (row.get("tiers") or {}).get(POINT_TIER.get(label, ""))
            if not t:
                out.append(f"{key} {label}: no tier for the point")
                continue
            why = AV.raid_point_set_problem(p, t, root)
            if why:
                out.append(f"{key} {label}: {why}")
            elif p.get("pin") != row.get("pin"):
                out.append(f"{key} {label}: weights on simulator {p.get('pin')}, the tier row on {row.get('pin')}")
    return out


def cons_record_path(cls, spec, tank):
    return R1211 / f"cons-measure-{cls}-{SM.slug(spec.replace(' (tank)', ''))}{'-tank' if tank else ''}-1211.json"


def cons_problems(table, pt, cons_record, pin, root=ROOT, bag_of=PS.list_bag):
    """Each pick's consumables record against the pick's True Pre-BiS set on disk. cons_record(cls, spec, tank) returns the record."""
    out = []
    for key, cls, spec, tank, pk in picks(table):
        rec = cons_record(cls, spec, tank)
        if not rec:
            out.append(f"{key}: no consumables record")
            continue
        if rec.get("build") != pk["build"]:
            out.append(f"{key}: consumables measured on {rec.get('build')}, the pick is {pk['build']}")
            continue
        if str(rec.get("pin") or "")[:9] != pin:
            out.append(f"{key}: consumables measured on simulator {rec.get('pin')}, now {pin}")
            continue
        t = (((pt.get("rows") or {}).get(key) or {}).get("tiers") or {}).get("prebis") or {}
        if not t.get("set") or not (root / t["set"]).exists():
            out.append(f"{key}: no True Pre-BiS set in the tier record to judge the consumables against")
            continue
        if not rec.get("set_content_sha"):
            out.append(f"{key}: the consumables record carries no set_content_sha (cons_stamp_1214.py, or measure again)")
            continue
        bag = None if tank else bag_of(cls, spec.replace(" (tank)", ""))
        disk = PS.content_sha(root / t["set"], bag)
        if rec["set_content_sha"] != disk:
            extra = f" (measured with bag {rec.get('bag')}, the page's is {bag})" if rec.get("bag") != bag else ""
            out.append(f"{key}: consumables measured on another content of {t['set']} ({rec['set_content_sha']}, disk {disk}){extra}")
    return out


def pushed_problem(head, folder=R1211 / "pushed-picks"):
    f = folder / f"pick-table-{head}.json"
    return [] if f.exists() else [f"no pick table for origin/main ({head}): save_pushed_picks_1214.py {head}"]


def first_problems(blocks, snap, sha_of, first_of):
    """D's first-choice guard: each block's set sha and first choices against the snapshot. sha_of(block), first_of(block) -> {index: id}."""
    out = []
    for b in blocks:
        s = (snap.get("blocks") or {}).get(b["key"])
        if not s:
            out.append(f"{b['key']}: not in D's snapshot")
            continue
        if sha_of(b) != s.get("set_sha"):
            out.append(f"{b['key']}: its set changed since D's start ({s.get('set_sha')} -> {sha_of(b)})")
        f = first_of(b)
        moved = sorted(i for i in set(f) | set(s.get("first") or {}) if f.get(i) != (s.get("first") or {}).get(i))
        if moved:
            out.append(f"{b['key']}: first choices moved in slots {moved}")
    return out


def alts_problems(blocks, current):
    """current(block) -> D's record of the block when raced against its set now, else None."""
    return [f"{b['key']}: no stage D record raced against its set as it is now" for b in blocks if current(b) is None]


def effects_problems(item_effects, sha_now, pin):
    """item_effects: forever-gear-values.json's {"class|spec[|tank]": {point: {"set_sha", "pin", "items"}}}; sha_now(spec key, point) ->
    the block's set sha on disk (None when the point names no block)."""
    out = []
    for sk, pts in sorted((item_effects or {}).items()):
        for label, p in sorted(pts.items()):
            now_ = sha_now(sk, label)
            if now_ is None:
                out.append(f"{sk} {label}: no such list block")
            elif p.get("set_sha") != now_:
                out.append(f"{sk} {label}: measured on set {p.get('set_sha')}, the set is {now_} now")
            if p.get("pin") != pin:
                out.append(f"{sk} {label}: measured at pin {p.get('pin')}, the simulator is at {pin}")
    return out


def stage_d(skip, pin):
    """The three stage D checks, each on only once its record exists."""
    import d_blocks as DB
    import gear_tables as GTB
    res = {}
    sp = GTB.data()["specs"]
    blocks = DB.blocks(list(sp))
    snap = load(DB.SNAPSHOT) if DB.SNAPSHOT.exists() else None
    rec = DB.load()

    def first_of(b):
        sk = "|".join([b["cls"], b["spec"]] + ([b["role"]] if b["role"] else []))
        return {str(r["index"]): r["id"] for r in sp[sk]["lists"][b["lk"]]["rows"]}
    if "first" not in skip and snap and not snap.get("closed"):
        res["first"] = first_problems(blocks, snap, DB.block_sha, first_of)
    if "alts" not in skip and snap:
        res["alts"] = alts_problems(blocks, lambda b: DB.current(b["key"], b, rec))
    gv = load(DATA / "characters" / "addon" / "forever-gear-values.json")
    if "effects" not in skip and gv.get("item_effects"):
        lk = {"True Pre-BiS": "prebis", "Easy Pre-BiS": "dungeon"}
        by = {b["key"]: b for b in blocks}

        def sha_now(sk, label):
            parts = sk.split("|")
            b = by.get(DB.key_of(parts[0], parts[1], lk.get(label, "?"), parts[2] if len(parts) > 2 else None))
            return DB.block_sha(b) if b else None
        res["effects"] = effects_problems(gv["item_effects"], sha_now, pin)
    return res


def run_rc(cmd, label, runner=subprocess.run):
    """[] when the command exits 0, else its last lines as the problem."""
    p = runner(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    if p.returncode == 0:
        return []
    tail = [x for x in (p.stdout or "").splitlines() + (p.stderr or "").splitlines() if x.strip()][-12:]
    return [f"{label} (exit {p.returncode}): " + (" | ".join(tail) or "no output")]


def tree_problem(commit, runner=subprocess.run):
    p = runner(["git", "diff", "--name-only", commit, "--", *TREE_PATHS], capture_output=True, text=True, cwd=str(ROOT))
    if p.returncode:
        return [f"git diff against {commit} failed: {p.stderr.strip()}"]
    files = [x for x in p.stdout.splitlines() if x.strip()]
    return [f"the tree differs from {commit} in {len(files)} checked files: " + ", ".join(files[:8])] if files else []


def gate(skip=(), commit=None, runner=subprocess.run):
    """{check: [problems]} for every check not skipped."""
    res = {}
    table = load(PICK_TABLE)["table"]
    pt = load(HERE / "page-tiers.json")
    if "pages" not in skip:
        res["pages"] = [f"{c} {e}: {', '.join(l)}" for c, es in sorted(PS.stale_entries().items()) for e, l in sorted(es.items())]
    if "tiers" not in skip:
        res["tiers"] = [f"{k}: {w}" for k, w in PS.stale_tiers(table=table, rec=pt)]
    if "weights" not in skip:
        def tw(cls, label):
            f = DATA / "characters" / "weights" / f"{cls}-tank{TANK_FILE[label]}.json"
            return load(f) if f.exists() else None
        res["weights"] = weights_problems(table, pt, load(HERE / "addon-weights.json"), tw)
    if "cons" not in skip:
        def cr(cls, spec, tank):
            f = cons_record_path(cls, spec, tank)
            return load(f) if f.exists() else None
        res["cons"] = cons_problems(table, pt, cr, pin_now())
    if "upstream" not in skip:
        res["upstream"] = run_rc([sys.executable, "-u", str(R1211 / "upstream_fresh_1214.py")], "upstream rotations differ", runner)
    if "pushed" not in skip:
        subprocess.run(["git", "fetch", "-q", "origin"], cwd=str(ROOT))
        head = subprocess.run(["git", "rev-parse", "--short=8", "origin/main"], cwd=str(ROOT), capture_output=True, text=True).stdout.strip()
        res["pushed"] = pushed_problem(head)
    if "lists" not in skip:
        res["lists"] = run_rc([sys.executable, "-u", str(HERE / "gear_check.py"), "--lists-final", "--quiet"], "gear_check --lists-final",
                              runner)
    res.update(stage_d(skip, pin_now()))
    if commit:
        res["tree"] = tree_problem(commit, runner)
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--commit", help="the commit about to be pushed: the checked files must be its own")
    ap.add_argument("--skip", default="", help="checks to leave out, comma-separated (never in the push step)")
    a = ap.parse_args()
    res = gate(skip=tuple(x for x in a.skip.split(",") if x), commit=a.commit)
    bad = 0
    for k, probs in res.items():
        for p in probs:
            print(f"FAIL {k}: {p}")
        print(f"== {k}: {len(probs)} problem{'s' if len(probs) != 1 else ''}")
        bad += len(probs)
    print(f"freshness gate: {'PASS' if not bad else f'FAIL ({bad} problems)'}")
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
