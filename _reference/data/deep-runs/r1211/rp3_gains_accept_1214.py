"""rp3_gains_accept_1214.py (re-pin step 3; the Delegator, 2026-12-15 06:03): the three rows the step-3 gains check stopped on are kept as
pushed. Keep-on-tie (0.2% on the mean) decides; each is behind the pre-12-11 set by 0.10% at most on the new pin, a tie flipping with the
roll model. Writes r1211/rp3-gains-accept-1214.json with both pins' numbers (the new pin from remake-gains-rp3.json; the old pin from the
earlier gains runs that raced the same pair, where one did) and touches r1211/rp3mk/8-gains-check so the lane goes on.

    python _reference/data/deep-runs/r1211/rp3_gains_accept_1214.py"""
import json
import pathlib

H = pathlib.Path(__file__).resolve().parent
ROWS = [("druid", "Balance", "prebis"), ("warrior", "Arms", "prebis"), ("warrior", "Arms", "bis")]
OLD = {"remake-gains-1211-stageA.json": "9774cb963 (stage A, 2026-12-11)", "remake-gains-1212b.json": "9774cb963 (2026-12-12b)"}


def rows_of(name):
    p = H / name
    return {(r.get("class"), r.get("spec"), r.get("list")): r for r in json.load(open(p, encoding="utf-8"))} if p.exists() else {}


def main():
    new = rows_of("remake-gains-rp3.json")
    olds = {f: rows_of(f) for f in OLD}
    out = {"decision": "kept as pushed (the Delegator, 2026-12-15 06:03): keep-on-tie (0.2% on the mean) decides; each is behind the "
                       "pre-12-11 set by 0.10% at most on the new pin, a tie flipping with the roll model",
           "check": "gains_check_1211.py: below the before-lane base on both seeds (base: r1211/before/tiers, the sets before the 12-11 "
                    "lane, hard-coded in remake_gains_1211.py; E list: the 0.2% floor on the mean and a base that follows "
                    "WOW_FOREVER_BEFORE_DIR)",
           "rows": []}
    for k in ROWS:
        r = new[k]
        row = {"class": k[0], "spec": k[1], "list": k[2], "base": r.get("base"),
               "new_pin": {"pin": "3e9640d89", "dps": r.get("dps"), "gain": r.get("gain"),
                           "mean": round(sum(r["gain"]) / 2, 5)}, "old_pin": []}
        for f, label in OLD.items():
            o = olds[f].get(k)
            if o and o.get("gain"):
                row["old_pin"].append({"pin": label, "file": f, "dps": o.get("dps"), "gain": o.get("gain")})
        if not row["old_pin"]:
            row["old_pin_note"] = "no earlier gains run raced this pair with numbers (the 12-11 rows have no gain)"
        out["rows"].append(row)
    (H / "rp3-gains-accept-1214.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    (H / "rp3mk" / "8-gains-check").touch()
    for x in out["rows"]:
        print(x["class"], x["spec"], x["list"], "new", x["new_pin"]["gain"], "old", [o["gain"] for o in x["old_pin"]] or "-")
    print("marker rp3mk/8-gains-check touched")


if __name__ == "__main__":
    main()
