# Wowhead Forever, quest 7505 "Frost Shock and You" (read 2026-12-14)

One page read in the user's Chrome (the standing scan yes; the Delegator's request), https://www.wowhead.com/forever/quest=7505,
HTTP 200. The facts box, as the page shows it:

    Level: 60
    Requires level 54
    Type: Dungeon
    Side: Both
    Start:  Frost Shock and You
    End: Lorekeeper Javon
    Not sharable
    Added in patch 1.13.2 "Classic"

Rewards: Royal Seal of Eldre'Thalas (18471). The item page was not read: the quest page settles the side.

Use: raidsim/item-sources.json records this quest with side 2 (Horde) for item 18471 (fetched 2026-11-25), so the Horde-only
check (page_lint, gear_tables.other_side_only) failed the shaman Elemental lists' trinket. The correction is raidsim/side-reads.json
(read first by other_side_only), not item-sources.json: that file is in the list maker's fingerprint.

## Quest 7668 "The Darkreaver Menace" (read the same day, more than 20 s later)

https://www.wowhead.com/forever/quest=7668, HTTP 200. The facts box:

    Level: 60
    Requires level 58
    Type: Dungeon
    Side: Horde
    Races:  Orc,  Tauren, Troll
    Class:  Shaman
    Start: Sagorne Creststrider
    End: Sagorne Creststrider

Rewards: Helm of Latent Power (18807); 200 reputation with Horde. item-sources.json's side 2 for this quest is right: the helm is
Horde-only and leaves the Alliance tables (the Elemental/Enhancement hybrid's Easy Pre-BiS third head).
