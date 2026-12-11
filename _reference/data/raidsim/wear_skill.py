"""The profession an item asks for to be worn (the Delegator's ruling of 2026-12-11 on the Arcanite Dragonling: such an item stays eligible
and is marked): {item id: (profession, skill)} from the client's ItemSparse (wear-skills.json)."""
import functools
import json
import pathlib


@functools.lru_cache(maxsize=None)
def _items():
    p = pathlib.Path(__file__).resolve().parent / "wear-skills.json"
    return json.load(open(p, encoding="utf-8"))["items"] if p.exists() else {}


def need(iid):
    """("Engineering", 300) or None."""
    x = _items().get(str(iid))
    return (x[0], x[1]) if x else None


def words(iid):
    """"Engineering 300 to wear it", or None."""
    x = need(iid)
    return f"{x[0]} {x[1]} to wear it" if x else None
