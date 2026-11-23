# SpellReagents for the crafted gear, client 1.60.1.71037 (2026-11-23)

From wago.tools' DB2 exports (`https://wago.tools/db2/SpellReagents/csv?build=1.60.1.71037` and `SpellEffect` of the same build; the
full tables stay in `~/.wow-forever-tools/wago/`), for the gear lists (`raidsim/bind_types.py --extract-reagents`, read by
`raidsim/gear_lists.py`). `SpellReagents-crafts.csv` keeps every spell that makes an item of the simulator's database (a create-item
effect, 24, or the database's own recipe spell): `spell`, `creates` (the item), `reagents` (`item:count;...`). All 998 crafted items of
the database at the pin of 2026-11-22 have a row.

Why: Classic's dump does not know Forever's recipes. 97 of them take Malleable Essence of Nature (274030; its tooltip: "Acquired from
disenchanting items from Hyjal Summit or Barrow Deeps"): the 72 item-level-61 epics of the Hyjal vendor's patterns and 25 item-level-65
epics. By the user's accepted reading (raid-material crafts are raid items) they are True BiS items from 2026-12-09.

## SpellReagents-enchants.csv and reagent-items.csv (2026-11-23, Easy's enchant rule)

`raidsim/bind_types.py --extract-enchant-reagents ~/.wow-forever-tools/wago --build 1.60.1.71037`, for `gear_lists.easy_enchant` (the user's
approval of the audit session's item 4: Easy takes enchants whose recipe is common and whose materials are ordinary):
- `SpellReagents-enchants.csv` (`effect`, `item`, `spell`, `how`, `reagents`): the client's reagents of every enchant of the simulator's
  database, keyed by effect and formula item (one effect serves several enchants: Weapon - Agility and Gloves - Superior Agility share
  +15 Agility). The spell: the database's spellId, else Classic's craft spell of the same name, else the formula's taught spell
  (ItemXItemEffect -> ItemEffect 71037), else the craft that makes the carrier item (a kit). 198 of the 248 enchants have a row.
- `reagent-items.csv` (`item`, `class`, `subclass`, `quality`, `name`): the client's item class (Item 70888), quality and name
  (ItemSparse) of every reagent and, one level down, of the reagents of their crafts. Classic's dump files shards, cloth and ore all as
  7/0; the client's classes separate cloth, leather, metal and stone, herb, elemental and enchanting (the mined gems are "other", 7/11,
  which gear_lists.MINED_GEMS lists by hand).
