"""A dry eligibility diff (the audit session's ruling of 2026-12-01 ~13:xx, item 4, read-only): the whole database's list eligibility with
Lieutenant General Nokhor (15818) and the Colossi (15740-15742) added to gear_opt.EVENT_NPCS (the Gates of Ahn'Qiraj war's bosses, no
Forever source), against the snapshot taken without them (m1125/elig-post-bg-1201.json). Every loaded copy of gear_opt is patched in memory
(gear_tiers runs a private one); no file of the makers is touched. Writes m1125/elig-event-dry-1201.json and the diff
m1125/elig-event-dry-diff-1201.json."""
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent
sys.path[:0] = [str(DATA / "raidsim"), str(DATA)]
ADD = {15818, 15740, 15741, 15742}
import gear_tiers as GT  # noqa: E402,F401  (loads its private gear_opt and gear_lists)
n = 0
for name, mod in list(sys.modules.items()):
    if mod is not None and isinstance(getattr(mod, "EVENT_NPCS", None), set):
        mod.EVENT_NPCS |= ADD
        n += 1
for name, mod in list(sys.modules.items()):
    g = getattr(mod, "G", None)
    if g is not None and isinstance(getattr(g, "EVENT_NPCS", None), set):
        g.EVENT_NPCS |= ADD
        n += 1
# the live records' facts (gear_lists.added_sources) never consult EVENT_NPCS: a first dry run with the set alone moved nothing for that
# reason, so the facts of these creatures are dropped from the records' kinds too, in every loaded copy of gear_lists


def _filtered_added_sources(orig_json=__import__("json"), _path=DATA / "raidsim" / "item-sources.json"):
    out = {}
    for iid, r in orig_json.load(open(_path, encoding="utf-8")).get("items", {}).items():
        ks = []
        for f in r.get("facts") or []:
            if f.get("npc") in ADD:
                continue
            k = GLMOD.ADDED_KINDS.get(f.get("kind"))
            if k:
                ks.append((k, f"{f.get('name')} (item-sources.json: {f.get('placed') or 'Wowhead'}"
                              + (f", {f['objectives']}" if f.get("objectives") else "") + ")"))
        if ks:
            out[int(iid)] = ks
    return out


for name, mod in list(sys.modules.items()):
    if mod is not None and callable(getattr(mod, "added_sources", None)) and hasattr(mod, "ADDED_KINDS"):
        GLMOD = mod
        mod.added_sources = _filtered_added_sources
        n += 1
print(f"patched EVENT_NPCS and added_sources in {n} module copies", flush=True)
sys.argv = [str(HERE / "elig_pause_1130.py"), "--out", str(HERE / "m1125" / "elig-event-dry-1201.json")]
runpy.run_path(str(HERE / "elig_pause_1130.py"), run_name="__main__")
sys.argv = [str(HERE / "elig_diff_1130.py"), str(HERE / "m1125" / "elig-post-bg-1201.json"), str(HERE / "m1125" / "elig-event-dry-1201.json"),
            str(HERE / "m1125" / "elig-event-dry-diff-1201.json")]
runpy.run_path(str(HERE / "elig_diff_1130.py"), run_name="__main__")
