# Balance Druid — Raid (group)

[Druid](../README.md) > [Raid (group)](README.md) > Balance

**[Balance — Raid (34/0/17)](../research/raid/builds/balance-moonkin-sim-raid.md)** (34/0/17) — [open the talent tree](https://talentsforever.com/druid/60/5532221115001321--055313-12)

**Points with no effect on a boss:** **Dreamstate** (2; in a raid your Innervate goes to a healer, and this gives you 20% of its effect a point as well; the simulator casts Innervate only on yourself): no more useful legal talent was found for its points.

**Taken for raid utility:** **Improved Entangling Roots** (1) changes nothing the raid simulator measures: it is there for interrupt; **Natural Shapeshifter** (1) changes nothing the raid simulator measures: it is there for mana; **Subtlety** (3) changes nothing the raid simulator measures: it is there for threat.

> 🔬 Derived build: the community simulator's own preset talents (Moonkin), raced against this project's builds in a full raid, where they came out ahead. A model of the beta, to check at launch.

## How to play

**Before the pull:** **Wrath**.

**Then press the first one that is ready**, top to bottom:

1. **Moonfire** and **Insect Swarm**: keep them on the target
2. **Starfire** (timing: see below)
3. **Wrath**

**Wrath** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Moonfire**: in the last 2.5 seconds of the fight, when there is no time left for another **Wrath**
- **Innervate**: when you run out of mana (needed in about 7 of 10 fights)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

The simulator's own Balance rotation on the simulator's Moonkin build: start two **Wrath** casts before the pull, keep **Moonfire** and **Insect Swarm** on the boss, cast **Starfire** while **Eclipse** has a charge and **Wrath** otherwise, about 45 **Starfire** to 26 **Wrath** a fight. In the last 2.5 seconds, an instant **Moonfire**.

**Why it works**

- **Moonkin Form** for the whole fight: it gives all party or raid members within 45 yards 3% critical strike chance, and 10% more Arcane and Nature damage for you. You cannot heal while in the form.
- **Wrath** first: the rotation starts two before the pull, timed so the first lands as the fight begins, because each landed **Wrath** gives **Eclipse** 2 charges (up to 4, for 15 seconds) and each charge makes one **Starfire** faster.
- **Moonfire** whenever it has fallen off the boss, then **Insect Swarm** whenever it has fallen off, while more than 8 seconds of the fight are left: 14 and 11 casts a fight, 16% and 14% of your damage. Recast each one when it runs out, not before: recasting a running one throws away the ticks it had left.
- **Starfire** while **Eclipse** has a charge left after the cast you are in: 45 casts a fight, 54% of your damage.
- **Wrath** fills every other gap, and it goes first when **Moonfire** or **Insect Swarm** would run out during the cast, so the landing **Wrath** renews **Eclipse** before you recast the damage over time: 26 casts a fight, 16% of your damage.

**Caveats**

- Moving: **Starfire** needs 3 seconds standing still. Refresh **Insect Swarm** or **Moonfire** while you move, then go back to **Starfire**.
- Damage taken pushes your casts back, and this build has no **Nature's Focus**: press **Barkskin** (1-minute cooldown, no pushback for 15 seconds) when the raid is taking damage. The alternative below keeps all five points of that talent for 0.6% less damage.
- Five of the build's points do nothing on a boss: **Improved Entangling Roots** (Roots deals 25% more damage and its targets can take 25% more damage before it breaks), **Subtlety** 3 (less threat from your spells) and **Natural Shapeshifter** (cheaper shapeshifts). On trash they keep a rooted add in place longer, your threat lower and your mana for a form change.
- **Dreamstate** 2 does nothing in the simulator, which casts **Innervate** only on yourself (0.7 times a fight). In a raid your **Innervate** goes to a healer, and **Dreamstate**'s 2 points give you 40% of its effect as well.

**When to change it**

- In the last 2.5 seconds of a fight, cast **Moonfire**: its first hit lands at once, where a **Starfire** would not finish.
- In the last 8 seconds, recast neither **Moonfire** nor **Insect Swarm** for their ticks: most would land on nothing.
- On several enemies the list casts **Hurricane**: on 5 or more, on 3 or more with under 14 seconds left, and on 4 once **Moonfire** and **Insect Swarm** tick on every one; below that it keeps up to four **Moonfire** and **Insect Swarm** at once.
- If you end fights with mana to spare, give your **Innervate** to a healer: with **Dreamstate**'s 2 points you get 40% of its effect as well.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Balance | 34 | Starlight Wrath 5, Genesis 5, Moonglow 3, Moon and Stars 2, Nature's Majesty 2, Nature's Reach 2, Improved Entangling Roots 1, Nature's Splendor 1, Insect Swarm 1, Vengeance 5, Nature's Grace 1, Eclipse 3, Dreamstate 2, Moonkin Form 1 |
| Restoration | 17 | Heart of the Wild 5, Naturalist 5, Reflection 3, Natural Shapeshifter 1, Subtlety 3 |

## The numbers

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 873 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 733; True Pre-BiS 873 (+19.1% over Easy Pre-BiS); True BiS 873 (+19.1% over Easy Pre-BiS), 0.0% below True Pre-BiS (both sets were chosen on the earlier simulator version, 03b1a2c, and measured again on the current one, which moved them unevenly; they are made again with the raids' loot).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.5.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Halycon's Muzzle](https://www.wowhead.com/forever/item=13961) | quest: Maxwell's Mission | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Waterspout Boots](https://www.wowhead.com/forever/item=18322) | Hydrospawn, Dire Maul, about 19% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397) | Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: spells 7.8% (cap 17%).*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Halycon's Muzzle](https://www.wowhead.com/forever/item=13961) | quest: Warlord's Command | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Waterspout Boots](https://www.wowhead.com/forever/item=18322) | Hydrospawn, Dire Maul, about 19% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397) | Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: spells 7.8% (cap 17%).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.6.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Feralheart Sash](https://www.wowhead.com/forever/item=226772) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** (Alliance; Horde: [its own copy](https://www.wowhead.com/forever/item=20220), the same name and stats) | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, for Tarnished Undermine Reals | - |

*Hit: spells 7% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 250 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Feralheart Sash](https://www.wowhead.com/forever/item=226772) | Tier 0.5 chain, sold by Mokvar | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) (Horde; Alliance: [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), the same stats) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** (Horde; Alliance: [its own copy](https://www.wowhead.com/forever/item=20069), the same name and stats) | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, for Tarnished Undermine Reals | - |

*Hit: spells 7% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 250 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Feralheart Wraps](https://www.wowhead.com/forever/item=226775) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, for Tarnished Undermine Reals | - |

*Hit: spells 8% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 325 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.6.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Feralheart Sash](https://www.wowhead.com/forever/item=226772) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about as good)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, for Tarnished Undermine Reals | - |

*Hit: spells 6% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 250 Tarnished Undermine Reals.*

**Horde**

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Feralheart Sash](https://www.wowhead.com/forever/item=226772) | Tier 0.5 chain, sold by Mokvar | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about as good)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, for Tarnished Undermine Reals | - |

*Hit: spells 6% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 250 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Feralheart Wraps](https://www.wowhead.com/forever/item=226775) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) (needs Skin of Shadow x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about as good)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, for Tarnished Undermine Reals | - |

*Hit: spells 7% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 250 Tarnished Undermine Reals.*

*3 of the 11 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Spellblasting Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold); Elixirs: Elixir of Nature Power (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold), Elixir of the Mongoose (made by alchemists; about 90 silver), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Changed in the game since this page's data:**

- Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Insect Swarm lasts 4 sec longer); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists.

**Notes on the lists:**

- These lists were made before Balance's rework of 2026-11-25, for the earlier Balance build; this page's build is measured in them as shown.

## Other builds of this spec

- [Balance — Raid (38/0/13)](../research/raid/builds/balance-eclipse-preset-raid.md) (38/0/13, 868 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/5532223115221301--5053-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-10 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

