import sys, multiprocessing
sys.path[:0] = ["F:/wow-forever/_reference/data/heallab", "F:/wow-forever/_reference/data"]
import heal_worker as W
import json, paths


def main():
    data = {b["id"]: b for b in json.load(open(paths.builds_json("forever", "paladin"), encoding="utf-8"))["builds"]}
    al = {n: r for v in data["holy-ml-heal"]["allocation"].values() for n, r in v if r}
    mv = {n: r for n, r in al.items() if n != "Infusion of Light"}; mv["Boundless Light"] = 2
    no = {n: r for n, r in al.items() if n != "Infusion of Light"}
    print(al)
    with multiprocessing.Pool(11, initializer=W.init, initargs=("paladin",)) as pool:
        rows = [(k, w, s) for k in ("pick", "move", "no IoL") for w in (True, False) for s in (91, 92, 93)]
        B = {"pick": al, "move": mv, "no IoL": no}
        res = pool.map(W.capacity_with, [("paladin", B[k], list(range(s * 100000, s * 100000 + 400)), 10, {"HOLY_POWER_WHOLE_CRIT": w}) for k, w, s in rows], chunksize=1)
    c = {r: x[0] for r, x in zip(rows, res)}
    for w in (True, False):
        print("225" if w else "175", {k: [f"{c[k, w, s]:.4f} ({c[k, w, s] / c['pick', w, s] - 1:+.2%})" for s in (91, 92, 93)] for k in B})


if __name__ == "__main__":
    main()
