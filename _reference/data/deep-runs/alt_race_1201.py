"""The exact gaps of the "otherwise" rows for five items (the audit session's ruling of 2026-12-01 ~13:xx, item 5): Elemental Focus Band
(20682), Wavefront Necklace (20685), Teebu's Blazing Longsword (1728), Blade of Hanna (2801), Hand of Edward the Odd (2243). For every
damage pick's list set that wears one of them (each list and its no-PvP and faction sets, from the spec's ML record blocks): the set as
shown against the set with the slot's "otherwise" in its place (gear_tables.raced_alt with no auction buy, else the list row's own
fallback), the slot's enchant kept, in the page setting (page_setting.page_config: the set's hunter bag, the target type the set allows),
10,000 fights on seeds 1 and 2, both builds on the same fights. Healers are in no simulator: their Wavefront Necklace rows keep the
records' state. Writes deep-runs/m1125/alt-race-1201.json; gear_tables.raced_alt reads it before the screens."""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
import run as R  # noqa: E402
import page_setting as PS  # noqa: E402
import paths  # noqa: E402
import spec_modes as SM  # noqa: E402
import gear_tables as G  # noqa: E402

ITEMS = {20682, 20685, 1728, 2801, 2243}
OUT = HERE / "m1125" / "alt-race-1201.json"
TABLE = HERE / "m1125" / "pick-table-1201.json"


def bench(repo, cfg, tag):
    p = repo / "bench" / f"altrace-{tag}.json"
    p.write_text(json.dumps(cfg), encoding="utf-8")
    exe = repo / ("foreverbench.exe" if (repo / "foreverbench.exe").exists() else "foreverbench")
    r = subprocess.run([str(exe), "--config", str(p), "--root", str(repo)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(f"alt_race: bench failed ({tag}): {r.stderr[-800:]}")
    R.check_bench_stderr(r, tag)
    return {x["label"]: x for x in (json.loads(ln) for ln in r.stdout.splitlines() if ln.startswith("{"))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--iterations", type=int, default=10000)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    R.set_game("forever")
    repo = R.repo_path(argparse.Namespace(repo=None))
    table = json.load(open(TABLE, encoding="utf-8"))["table"]
    links = json.load(open(DATA / "raidsim" / "gear-links.json", encoding="utf-8"))["specs"]
    db = G._items()
    out = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
    import gear_tiers as GT
    gdb, zones = GT.load_db(repo)
    pools = {}

    def pool_of(lk):
        if lk not in pools:
            tier, rest = lk.split("-")[0], lk.split("-")[1:]
            side = next((r_.capitalize() for r_ in rest if r_ in ("alliance", "horde")), None)
            if side:
                pools[lk] = GT.pool_of(tier, zones, repo, nopvp="nopvp" in rest, side=side)
            else:   # a table both factions wear: an alternative both can wear (Eye of Orgrimmar is no Alliance ring)
                pa = GT.pool_of(tier, zones, repo, nopvp="nopvp" in rest, side="Alliance")
                ph = GT.pool_of(tier, zones, repo, nopvp="nopvp" in rest, side="Horde")
                pools[lk] = lambda it, pa=pa, ph=ph: pa(it) and ph(it)
        return pools[lk]
    for key, row in sorted(table.items()):
        cls, spec = key.split("|")
        pk = row.get("pick") or {}
        if "(tank)" in key or not pk.get("build"):
            continue
        rec = json.load(open(DATA / "raidsim" / "ml" / f"{cls}-{SM.slug(spec)}.json", encoding="utf-8"))
        L = (links.get(key) or {}).get("lists") or {}
        entry = R.SPECS[cls][pk["entry"]]
        b = {x["id"]: x for x in json.load(open(paths.builds_json("forever", cls), encoding="utf-8"))["builds"]}[pk["build"]]
        tal = R.talents_string(R.load_trees(repo, cls), R.alloc_of(b))
        for lk, blk in sorted((rec.get("gear") or {}).items()):
            if not isinstance(blk, dict) or not blk.get("gear") or lk not in L:
                continue
            f = ROOT / blk["gear"]
            items = json.load(open(f, encoding="utf-8"))["items"]
            for slot, x in enumerate(items[:17]):
                if not x or x.get("id") not in ITEMS:
                    continue
                k = f"{key}|{lk}|{slot}"
                if k in out and out[k].get("set_sha") == PS.content_sha(f, None):
                    continue
                lrow = next((r_ for r_ in L[lk]["rows"] if r_.get("index") == slot), {"id": x["id"], "index": slot})
                # the slot's raced candidates best first (the one-slot pass's screen), no auction buy, not in the set, and in this list's
                # own pool: a variant (no-PvP, one faction) takes the next candidate its pool allows (Songstone of Ironforge is no Horde ring)
                pool = pool_of(lk)
                cands = sorted(((g_, i_) for i_, g_ in (G._races()[1].get((f"{cls}|{spec}|{lk.split('-')[0]}", slot)) or {}).items()),
                               reverse=True)
                have = {y.get("id") for y in items if y}
                alt_id = next((i_ for g_, i_ in cands if i_ != x["id"] and i_ not in have and not G._ah_buy(i_) and i_ in gdb
                               and pool(gdb[i_])), None)
                if not alt_id and (lrow.get("hard") or {}).get("fallback_url"):
                    alt_id = int(lrow["hard"]["fallback_url"].rsplit("=", 1)[1])
                if not alt_id:
                    out[k] = {"item": x["id"], "slot": slot, "alt": None, "why": "no candidate in the records"}
                    print(f"{k}: no candidate", flush=True)
                    continue
                if a.dry:
                    print(f"{k}: {db[x['id']]['name']} against {db[alt_id]['name']}", flush=True)
                    continue
                alt_items = [dict(y) if y else y for y in items]
                alt_items[slot] = {"id": alt_id, **({"enchant": x["enchant"]} if x.get("enchant") else {})}
                tier = lk.split("-")[0]
                bag = PS.list_bag(cls, spec, tier) if cls == "hunter" else None
                tt = PS.target_type(cls, {"a": items, "b": alt_items})
                gains = []
                for s in (1, 2):
                    cfg = PS.page_config(cls, pk["entry"], entry, repo, a.iterations, tt, bag)
                    cfg.update(seed=R.sim_seed(s), builds=[{"label": "cur", "talents": tal, "gear_json": {"items": items}},
                                                           {"label": "alt", "talents": tal, "gear_json": {"items": alt_items}}])
                    res = bench(repo, cfg, f"{cls}-{SM.slug(spec)}-{lk}-{slot}-{s}")
                    gains.append(res["alt"]["dps"] / res["cur"]["dps"] - 1)
                out[k] = {"item": x["id"], "item_name": db[x["id"]]["name"], "slot": slot, "alt": alt_id, "alt_name": db[alt_id]["name"],
                          "gains": [round(g, 5) for g in gains], "less": round(-sum(gains) / 2, 5), "iterations": a.iterations,
                          "set": blk["gear"], "set_sha": PS.content_sha(f, None)}
                print(f"{k}: {db[x['id']]['name']} -> {db[alt_id]['name']}: {out[k]['less']:+.2%} less "
                      f"({gains[0]:+.3%} / {gains[1]:+.3%})", flush=True)
                OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    if not a.dry:
        OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
