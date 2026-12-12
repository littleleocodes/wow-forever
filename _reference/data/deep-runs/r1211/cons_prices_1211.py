"""READ ONLY (the consumables pages' part C, 2026-12-11; the Delegator's price rule): for each item, the median over the last HOURS hours of
the hourly cheapest unit price on house 110 (the add-on's scans and the API files together, the auctions and the commodities files: consumables are commodities, which
characters/market.py does not read), the number of
windows it was listed in, the window's end, and the five-week usual price from characters/cache/market-110.json beside it.
duckdb read_only, one short connection, never between :25 and :30. Usage: cons_prices_1211.py [--hours 72] id [id ...] [--json out]"""
import argparse
import datetime
import json
import pathlib
import statistics
import sys

DB = "F:/wow-addons/data/forever_ah.duckdb"
CACHE = pathlib.Path("F:/wow-forever/_reference/data/characters/cache/market-110.json")


def recent(ids, hours=72, house=110):
    if 25 <= datetime.datetime.now().minute <= 30:
        sys.exit("the auction database is not read between :25 and :30")
    import duckdb
    con = duckdb.connect(DB, read_only=True)
    try:
        t_end = max(con.execute("select max(n.t_local) from snapshots n join snapshot_status s using (snapshot_id) where s.usable").fetchone()[0] or 0,
                    con.execute("select max(lm_t) from api_files where house = ? and kind in ('auctions', 'commodities')", [house]).fetchone()[0] or 0)
        t0 = t_end - hours * 3600
        ph = ",".join("?" * len(ids))
        scans = con.execute(
            f"select a.item_id, n.t_local, min(a.buyout * 1.0 / a.count) from auctions a join snapshot_status s using (snapshot_id) "
            f"join snapshots n using (snapshot_id) where s.usable and a.buyout > 0 and a.count > 0 and n.t_local >= ? and a.item_id in ({ph}) "
            f"group by 1, 2", [t0] + list(ids)).fetchall()
        api = con.execute(
            f"select a.item_id, f.lm_t, min(a.unit_price) from api_auctions a join api_files f using (file_id) where f.house = ? and "
            f"f.kind in ('auctions', 'commodities') and a.unit_price > 0 and f.lm_t >= ? and a.item_id in ({ph}) group by 1, 2", [house, t0] + list(ids)).fetchall()
        n_windows = (con.execute("select count(*) from snapshots n join snapshot_status s using (snapshot_id) where s.usable and n.t_local >= ?",
                                 [t0]).fetchone()[0]
                     + con.execute("select count(distinct lm_t) from api_files where house = ? and kind in ('auctions', 'commodities') and lm_t >= ?", [house, t0]).fetchone()[0])
    finally:
        con.close()
    seen = {}
    last = {}
    for item, t, price in list(scans) + list(api):
        seen.setdefault(item, []).append(price)
        if item not in last or t > last[item][0] or (t == last[item][0] and price < last[item][1]):
            last[item] = (t, price)
    old = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {"items": {}}
    out = {"hours": hours, "to": datetime.datetime.fromtimestamp(t_end).isoformat(timespec="minutes"), "windows": n_windows,
           "five_weeks": {"from": old.get("from"), "to": old.get("to")}, "items": {}}
    for i in ids:
        v = seen.get(i)
        o = old["items"].get(f"{i}:")
        out["items"][str(i)] = {"listed": len(v) if v else 0, "median": round(statistics.median(v)) if v else None,
                                "five_weeks": o[1] if o else None,
                                "latest": round(last[i][1]) if i in last else None,
                                "latest_at": datetime.datetime.fromtimestamp(last[i][0]).isoformat(timespec="minutes") if i in last else None}
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+", type=int)
    ap.add_argument("--hours", type=int, default=72)
    ap.add_argument("--json")
    a = ap.parse_args()
    r = recent(a.ids, a.hours)
    print(f"last {a.hours} h to {r['to']} ({r['windows']} windows); five weeks {r['five_weeks']['from']} to {r['five_weeks']['to']}")
    for i, v in r["items"].items():
        m, f = v["median"], v["five_weeks"]
        flag = " (differs by more than a quarter)" if m and f and abs(m - f) > 0.25 * f else ""
        lt = v["latest"]
        now = f"; cheaper right now: {lt / 1e4} g at {v['latest_at']}" if m and lt and lt < 0.75 * m else ""
        print(f"  {i}: {m / 1e4 if m else None} g over {v['listed']} windows; five weeks {f / 1e4 if f else None} g{flag}{now}")
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
