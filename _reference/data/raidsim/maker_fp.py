"""The list maker's code and pool fingerprint (2026-11-25, the audit session's condition 1 after a resume read steps made under the old
code as done): a hash of the files that decide a list set, the maker's code and the pool's data. make_lists stores it in its step state
(a step made under another fingerprint is not done) and gear_tiers.make in every list record (`maker_fp`); gear_check --lists-final fails
a page set whose record carries another one.
Lines ending with the tag "# maker_fp" are left out of the hash: they are the call sites that store and compare the fingerprint itself,
so adding them did not change the fingerprint of the sets made just before (the 93 sets of the lane of 2026-11-25)."""
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
CODE = ["gear_tiers.py", "gear_opt.py", "gear_lists.py", "make_lists.py"]
DATA = ["item-sources.json", "rep-attainable.json", "tooltip-standing.json", "class-weapons.json", "recipe-rep.json", "quest-raid-items.json",
        "weapon-variants.json"]   # (2026-11-30) the weapon variants' families
TAG = "# maker_fp"
_FP = {}


def fingerprint():
    """12 hex characters over CODE (tagged lines out, line ends normalized) and DATA (bytes)."""
    if "v" in _FP:
        return _FP["v"]
    h = hashlib.sha256()
    for n in CODE:
        t = (HERE / n).read_text(encoding="utf-8").replace("\r\n", "\n")
        h.update(n.encode())
        h.update("\n".join(x for x in t.split("\n") if not x.rstrip().endswith(TAG)).encode("utf-8"))
    for n in DATA:
        p = HERE / n
        h.update(n.encode())
        h.update(p.read_bytes().replace(b"\r\n", b"\n") if p.exists() else b"-")
    _FP["v"] = h.hexdigest()[:12]
    return _FP["v"]


def raid_fingerprint():
    """8 hex characters over the raids' item facts (raid-sources.json, 2026-12-11). Not part of fingerprint(): those items are in True BiS
    only, so new raid facts send the True BiS steps back and leave the raid-free lists as made (make_lists' "@bis" steps)."""
    p = HERE / "raid-sources.json"
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n") if p.exists() else b"-").hexdigest()[:8]


def tagged():
    """[(file, line)] of the lines the hash leaves out (the audit session's limit, 2026-11-25: only lines that read or write the fingerprint
    may carry the tag; the count is printed beside the fingerprint so a growing number is seen)."""
    out = []
    for n in CODE:
        for x in (HERE / n).read_text(encoding="utf-8").splitlines():
            if x.rstrip().endswith(TAG):
                out.append((n, x.strip()))
    return out


if __name__ == "__main__":
    print(f"{fingerprint()} ({len(tagged())} tagged lines left out)")
