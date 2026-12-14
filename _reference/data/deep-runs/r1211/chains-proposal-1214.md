# Quest-chain steps: data and shape (final, 2026-12-14)

For the Delegator, to pass to Addons. The picture this serves is the user-approved GearCheck mockup
(F:/wow-addons/docs/mockups/gearcheck-layout-and-list-filter-v1.html, section 4). The data comes from
`deep-runs/r1211/chains_proposal_1214.py`, and the sample file is `deep-runs/r1211/chains-proposal-1214.json`
(8 Alliance chains, 127 KB unminified).

## What the data says

- **One chain per class, Alliance only**: 8 chains (no Alliance shaman in Classic's quest data). The user's rule of 2026-12-11, "no
  Horde lists at all", keeps Mokvar and the Horde steps out of the export (the Delegator, 2026-12-14); `side` stays in the shape and
  `--horde` writes both sides for research. Forever
  keeps Classic's quest ids for this chain: 8921, 8922, 8929 and 8997 are in Blizzard's Forever quest API.
- **Every chain has 28 steps**, the reward quest included. The picture's 26 was Classic's names written in by hand, and its
  "3/25" was the Levels files' `chain` field, which follows one link per quest and stops at 25.
  - The full walk follows every prerequisite. In Search of Anthion (8929) has no previous quest; Just Compensation names it as its
    next one, and a one-link walk ends there.
- **The count, settled:** total = the steps, the last (reward) quest included. A step is done when the game reports one of its
  quests finished. The sign reads "done/total" (for example 3/28). The hover reads "Step 28 of 28: you have done 3". The same number
  is used everywhere.
- **Alternatives.** Steps 19, 20, 22 and 23 each hold four quests. Only one is done, and which one is the player's choice of
  summoning route:
  - Mor Grayhoof, Blackrock Spire;
  - Isalien, Dire Maul;
  - Jarien and Sothos, Stratholme;
  - Kormok, Scholomance.

  Each quest's `kills` names its boss. Step 25 (Mea Culpa, Lord Valthalak, 8995) is the Valthalak summon.
- **Side.** Steps 1, 6, 7, 8, 16, 17, 27 and 28 have one quest per side (Deliana in Ironforge; Mokvar in Orgrimmar, not exported).
  The rest are both sides.
- **An Earnest Proposition** (8905-8920, one per class and side) is not a prerequisite of the chain in the quest data: it has no
  links either way. It stays a plain quest source (Forever's bracers name it), not step 1. The picture had put it first.

Decided by the Delegator on 2026-12-14: Alliance only; the 28-step count and its one rule; alternatives per step; the in-dungeon
givers with `basis`; An Earnest Proposition as a plain quest.

## Shape

```
"chains": {
  "tier-0.5|mage|alliance": {
    "name": "Tier 0.5", "class": "mage", "side": "alliance", "last": 9001, "total": 28,
    "steps": [
      {"quests": [8922], "name": "A Supernatural Device", "level": 60, "side": "alliance",
       "giver": {"type": "npc", "id": 16013, "name": "Deliana", "zone": "Ironforge", "map": 1455, "x": .., "y": ..},
       "hand_in": {...}},
      ...
      {"quests": [8966, 8967, 8968, 8969], "name": "The Left Piece of Lord Valthalak's Amulet", "level": 60, "side": "both",
       "kills": {"8966": [{"id": 16080, "name": "Mor Grayhoof"}], ...}, "giver": {...}, "hand_in": {...}},
      ...]}}
```

- `giver` and `hand_in` are built exactly as a Levels file's quest giver is (addon_levels.Places): `{zone, map, x, y}` in the open
  world, or `{zone, dungeon}`.
- Two givers stand inside dungeons, where Classic's dump has no spawns: Ysida Harmon (Stratholme) and the Spirit of Lord
  Valthalak (Blackrock Spire). Each is placed from the quest that sends you there, with a `basis` line, and is confirmed by its
  Wowhead Forever page before the file ships.

**Items join a chain by their source.** Only optional fields are added, and the converter's kinds are unchanged:

- (b) Vendor pieces: `{"kind": "vendor", "npc": <Deliana>, "chain": "tier-0.5|<class>|alliance", "after": <quest id>}`,
  read as "sold after <step name> (step N of 28)".
- (c) Summon drops: `{"kind": "drop", "npc": <boss>, "dungeon": .., "chain": .., "after": <the boss's route quest>}`, read as
  "summoned after ...". For example, Kormok's loot is after 8969 / 8992, and Valthalak's after 8995.
- (a) The steps themselves also go in `quests`, so the tabs can show any of them as they show other quests.
- (d) The Blacksmithing piece stays a craft and adds `chain` / `after` if a step teaches it.

## Final shape (Addons' answer, accepted by the Delegator on 2026-12-14; for the full E)

1. **Where:** in the Levels files. Each class file holds its own chain under a top-level `chains` key; there is no separate file.
2. **The old per-quest `chain` field stays** as it is on every quest, the Tier 0.5 steps included. The reader lets the `chains`
   block win where a quest is a step.
3. **No side "both".** QuestWay drops a quest whose side differs from the character's (GearCheck's Leveling.lua:519). A
   both-sides step carries no `side`, in `quests` and in the `chains` block alike. Only the eight one-side steps say
   "alliance".
4. **Six checks**, which the converter also runs (`chains_proposal_1214.check`, run in the export):
   - total == len(steps);
   - every step's quest ids are in `quests`;
   - `last` is in the final step;
   - every source's `chain` names a chain in the file;
   - `after` is a quest id of that chain;
   - every `kills` id is in `npcs` with its dungeon.
5. **Givers** keep `type` and `id`. An in-dungeon giver is `{zone, dungeon}` plus a `basis` line.
6. **Summon drops** (Mor Grayhoof, Isalien, Jarien and Sothos, Kormok, Lord Valthalak) are drop sources with `chain` and `after`
   (`summon_after`: the boss's quest in the first step that names it: 8966, 8967, 8968, 8969 and 8995), with no `summon` field.
   `summon` stays for summons outside a chain (Hel'nurath, Darkreaver).
7. **Vendor pieces** carry `chain` and no `after` (settled by the 5 reads, the Delegator, 2026-12-14): the block shows the chain as context
   only, never "sold after".

## Open before the file ships

1. **Which step unlocks Forever's vendor pieces.** Forever sells every Tier 0.5 piece from Deliana and Mokvar (new ids 230317 and
   230319, items 226772 and up, several per class). The guide export also lists city guards selling them for 25, 50 or 100 gold.
   Classic's quests gave the pieces as rewards; Forever's gate is not in our data. It needs these reads at the documented pace,
   about 2 minutes after tonight's 17 items (5 reads, approved by the Delegator on 2026-12-14):
   - Deliana's NPC page;
   - two item pages (226773 Feralheart Cowl, 226775 Feralheart Wraps);
   - the two in-dungeon givers.

   Until then `after` is left out, and the block shows the chain without "sold after".

   **Settled (read 2026-12-14 16:57-16:59Z; the Delegator's ruling the same day):** Deliana sells all 144 pieces for gold, with
   standing 0 on every row and no gate seen (no quest or reputation requirement on her Sells tab or on the two item pages). So the
   vendor rows get no `after`, and the chain shows only as context, not as "sold after". Feralheart Wraps is also a choice of An Earnest
   Proposition (84147). The in-dungeon givers: Ysida Harmon (16031) is the objective of Dead Man's Plea (8945, Stratholme) and starts
   Proof of Life (8946); the Spirit of Lord Valthalak (16073) is summoned by Lord Valthalak's Amulet (22048) and ends Mea Culpa, Lord
   Valthalak (8995, Blackrock Spire). Pages: ~/.wow-forever-tools/outside-lists/raw/2026-12-14/wowhead/chain-pages-1214.json.
2. Where it lives: settled (final shape, 1).
3. The old `chain` field: settled (final shape, 2).
