# Smite Priest — Raid (group)

[Priest](../README.md) > [Raid (group)](README.md) > Smite

*Smite and Holy Fire beside the priest's Shadow spells (Shadow Word: Pain, Mind Blast, Shadow Word: Death), on talents from all three trees.* (a hybrid: Discipline/Holy).

**[Smite — Raid](../research/raid/builds/smite-open-raid.md)** (17/17/17) — [open the talent tree](https://talentsforever.com/priest/60/50203003103-10505121002-502520010002-12)

**Points with no effect on a boss:** **Blessed Recovery** (2), **Holy Nova** (1; on trash: causes an explosion of holy light around the caster, causing 26 to 30 Holy damage to all enemy targets within 10 yards and healing all party members within 10 yards for 49 to 57), **Inspiration** (1) and **Twilight Focus** (1) are tier points for **Searing Light**; **Spirit Tap** (2) is a tier point for **Shadow Weaving**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Discipline/Holy — Smite), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

**Before the pull:** **Holy Fire**.

**Talents with no line below:** **Holy Nova**: a defensive or healing spell: cast it when you need it, it is not part of the damage rotation.

**Then press the first one that is ready**, top to bottom:

1. **Shadow Word: Pain**: keep it on the target, until the last 10 seconds of the fight
2. **Mind Blast**
3. **Inner Focus**, then straight away **Devouring Plague**; no global cooldown, so press it alongside the others
4. **Holy Fire**: keep it on the target, when you have at least 40% mana
5. **Inner Focus**, then straight away **Smite**; no global cooldown, so press it alongside the others
6. **Shadow Word: Death** (rank 3)
7. **Smite** when you have at least 25% mana
8. **Smite** (rank 4)

**Smite** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Smite** at its other ranks: in the last 10 seconds of the fight they take over from the rank the list casts until then
- **Mind Flay**: now and then (in about 1 of 16 fights)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Smite in a raid keeps **Shadow Word: Pain** on the boss, fires **Mind Blast** every time it is ready, keeps **Holy Fire** burning while your mana holds, casts **Shadow Word: Death** on cooldown and **Smite** in every gap. **Power in Light** is the tree's reason: your **Smite** deals 10% more while your **Holy Fire** or **Shadow Word: Pain** is on the target. 678 DPS in a full raid against the Shadow page's 920.

**Why it works**

- **Shadow Word: Pain** (8 casts, 18%) comes first: instant, 762 damage over 18 seconds, 24 with **Improved Shadow Word: Pain**, and the cheapest way to keep **Power in Light** on. Recast it when it falls off, not in the last 10 seconds.
- **Mind Blast** whenever it is ready (23 casts, 18%): 477-503 damage in a 1.5-second cast every 5.5 seconds with **Improved Mind Blast**. It costs more than a **Smite** but lands far more per cast; **Shadow Focus** gives it hit.
- **Inner Focus** goes into **Devouring Plague** at the pull: the plague is free that once (985 mana otherwise, which this build cannot halve) and runs 24 seconds. In a longer fight the second **Inner Focus** goes into a **Smite** for its 25% crit bonus.
- **Holy Fire** (6 casts, 8%): 184-232 damage plus 75 over 10 seconds in a 3-second cast with **Divine Fury**; one goes out 3 seconds before the pull, and the list recasts it as its burn ends while you have at least 40% mana. **Searing Light** adds 5% Holy damage, **Holy Specialization** 5% crit, **Holy Precision** 18% hit.
- **Shadow Word: Death** (9 casts, 7%) on its 18-second cooldown: the list casts rank 3 (the search measured it 0.5% ahead of rank 4: less mana for nearly the same hit).
- **Smite** is the filler (51 casts, 47%): 2 seconds with **Divine Fury**, 280 mana less **Mental Agility**'s 10%, 10% more under your **Shadow Word: Pain** or **Holy Fire**. The page's **Smite** lines are mana gates: the top rank above 25% mana; below that rank 4, the lowest rank the trainer teaches at level 20 or above (cheaper, about 25 of your 51 **Smite** casts, against 24 of the top rank); in the last 10 seconds the top rank again while you have 20% mana, else rank 7 (about 2 casts); only when you cannot afford even that does it channel **Mind Flay** (almost never in the simulator's raid fights).
- Mana: **Meditation** keeps half your regeneration going while you cast; the simulator's priest also uses two mana potions and two Demonic Runes a fight and still runs dry late. On the training dummy (your own buffs only) the last fight-length run (2026-11-24, before client 1.60.1.71309) was about a sixth lower in a 6-minute fight than in a 3-minute one.

**Caveats**

- This build has no **Penance** (it needs 20 Discipline points) and no **Power Infusion** or **Shadowform**: the full list's lines for them never fire. The Smite page is a showcase for the tree, 26% behind Shadow.
- **Shadow Word: Death** hits you for 30% of your maximum health each time the boss survives it, about 9 times a fight: your healers pay for that.
- When you must move, use the instants: **Shadow Word: Death**, and **Shadow Word: Pain** if it fell off. **Holy Fire**, **Smite** and **Mind Blast** all need you to stand still.
- Ranks taught below level 20 get much less from your spell power (Classic's rule: 3.75% less a level below 20, so rank 2 at level 6 gets under half). The simulator does not model that yet, so the page uses rank 4 (level 22) as the cheap **Smite**: rank 2 had looked 2.5% better only because of that gap, and without a cheap rank the build runs out of mana for 50 seconds of a 3-minute fight.

**When to change it**

- When the boss has under 3 seconds to live, cast **Smite** rather than a new **Holy Fire**: only a spell that finishes casting does damage.
- If healing is tight, cast **Shadow Word: Death** only in the last 20% of the boss's health, as the simulator's rotation for fighting alone does.
- Packs: **Holy Nova** hits everything within 10 yards and heals your party, and **Searing Light** gives each **Holy Fire** tick a 10% chance to make your next **Holy Nova** cost no mana.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Discipline | 17 | Power in Light 5, Twin Disciplines 2, Holy Precision 3, Mental Agility 3, Inner Focus 1, Meditation 3 |
| Holy | 17 | Holy Specialization 5, Divine Fury 5, Holy Nova 1 (tier point: needed to reach Searing Light), Blessed Recovery 2 (tier point: needed to reach Searing Light), Inspiration 1 (tier point: needed to reach Searing Light), Searing Light 2, Twilight Focus 1 (tier point: needed to reach Searing Light) |
| Shadow | 17 | Shadow Focus 5, Improved Mind Blast 5, Improved Shadow Word: Pain 2, Mind Flay 1, Shadow Weaving 2, Spirit Tap 2 (tier point: needed to reach Shadow Weaving) |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-03 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 678 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 589; True Pre-BiS 678 (+15.1% over Easy Pre-BiS); True BiS 680 (+15.5% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.6.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149) | quest: Falrin's Vendetta | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412) | Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388) | Postmaster Malown, Stratholme, about 23% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP** | battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Second Wind](https://www.wowhead.com/forever/item=11819) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904) | quest: It's Dangerous to Go Alone | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 1% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149) | quest: Falrin's Vendetta | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412) | Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388) | Postmaster Malown, Stratholme, about 23% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP** | battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Second Wind](https://www.wowhead.com/forever/item=11819) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) (needs Pyrite x4, Frilled Lichen x4) |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904) | quest: It's Dangerous to Go Alone | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) (needs Essence of Air, Essence of Water) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 1% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.9.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) (needs Stratholme Holy Water x5, Frayed Abomination Stitching x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001) | - | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** (Alliance; Horde: [its own copy](https://www.wowhead.com/forever/item=20220), the same name and stats) | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) (needs Stratholme Holy Water x5, Frayed Abomination Stitching x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001) | - | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) (Horde; Alliance: [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), the same stats) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** (Horde; Alliance: [its own copy](https://www.wowhead.com/forever/item=20069), the same name and stats) | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) (needs Stratholme Holy Water x5, Frayed Abomination Stitching x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001) | - | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.2.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) (needs Stratholme Holy Water x5, Frayed Abomination Stitching x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.3% less)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

**Horde**

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) (needs Stratholme Holy Water x5, Frayed Abomination Stitching x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.3% less)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) (needs Cerulean Dye x4, Magenta Dye x4) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) (needs Stratholme Holy Water x5, Frayed Abomination Stitching x2) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.3% less)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) (needs Blood of Heroes, Purple Lotus x6) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

*1 of the 11 sets here is a close call: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzElkFoHGUUx+fNTHa/vKRm+1mb6VDk61pluzjbb77NSpIeMu2p9KBFWPAiyezubHbaycyyMzGpXlKoUCRsJKLYikTUQylEvRjEk1qECAVzEo9FEHsptDmkB0VkdrJRkh6T9R1mvn2Pt+//fu8NfHicQAY0YJCDKWhAExYArgN8AnALgA52onIcHQV9aYiQTJ/ewjT5cxW0h09jmry9CtpHFqpk8UtAlXyxBJgidxvaFmCafP8uaI/OoEJ+nEaVLL8fxzbrcaJCfm6gQjbix9UKquSv1Tj9+mYGU2RxRvvQwhRZeF17EGdvetnTmXU398DjW5WL7U/hHZCvucsgb1VugvzH2dswePsW/P7Z0Ffn2+6iew+uuedIRzlY8K18ssQFL3JeNHnRMHmJl0xhci6MEhclwbnJORfrMmzIA7/J7x3CI9ivp7EvR8jHc9k09qFiFEO6DHTKbnqTQTNigouXDD5miNFxVm3Y/rRTY0GL2bWaU2OVKyxqOKwVRHbkBj4LHbtVbbBc6DgsnHEjx6g1Q6MbNpJw4VIY+Kf0Aj5HT+Ch7AD2i0RCu4yZ/FMkReULkp5CFWWTb6trl+lMDzQlMPrJnTJ9qwflhsUzmNb7UCErIaJOMJVLkY0PgKq6PC7Rld1jMLkhxvZZwxnktIDH8sNEof2XursQa0GVF0ohHs4PxSOpSDEbVEb48zsbQzX9qDjybwvdXVorU78H+BJiCrnz+BV6eS8qvt/1kj7vvkwXejGY47vJi1KX/FqZmvppPEmzu7+fXSnFnWG1y3RFpn9DAsc0BGe5GLw9W3MjFjph6Ab+OPMD1rL9yyyyZ6cbEas4XjDHBGdzDddzOr2E7sysZ0dBi027bzghc6OOuz7reawaOPW6W3UdPzo1nvzRCHN91vTsqsOCeuISLyaTnawFc37smTRNwQvNKwXWO6gXtgmZPIwPOZX8mqbPPgH6DsG1Mh3Qkw1Pk6/LT9w4c5/lJhv3aH5vMdPgxYMoltmq0Df3dmaO7HOxoziYRSQihSp5vAz69ltT7svr8FCuXVWkjo1YP4Cqyyhll5T+2CEt1K3D8VuSCtaxmzdi+2niRL1jv0yI+7Kmson8d7L0v1hkdU8Hai+sHnidsc7z1c+ts9sOayq+Ld2Azg/p3kReId8Mn/vPpYrDKFhwHi7Ca9CAJszDvPrPABHnRo4=); True Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzElk1sG0UUx/ftbrKTl5i4Q2m2qwpNTUFuxLqz4xjl4xA3p6oHqJAscUvW9jre1tm1vJsmhUtAPSBaHJRKoARQEHCoKpC4ECFOiF5SiUNOiBOqKkX0YtRySG+A1hsHlPSYuO/gGb+3s+//fu+tNHiKQBJ0YJCGGahCHZYA3gf4AuA2AB1oR+UoOgrGrUFCkj3GVdTIh62E/uh51MiDT0Bfy6NKbrQSqJJPt5KokY9aCf2bKdTIjVXQH0+gRpqthP77BKpkexlQIzc7x5fjJxVyz0GF/GOjSja2kqiQ9xzUyPZnoP85gRIq5K9a6lxy0023anyneKn5JXwA8nV3BeSd4hrIf5y/AwN3bsP2V4PfXWi6N937cN2dIm31kIcf5TM5LniW86zFs6bFczxnCYtzYea4yAnOLc652JRhS+5/IN9K4HHsMzTsSRPy+UJKwx5UzGxAV4DO2PXatF8PmeDiNZOPmWJ0nJWqtjfrlJnfYHa57JRZ8RoLqw5r+KEdur7HAsdulKosHTgOC+bc0DHL9cDshM04nLkc+N5ZI4Mv0dOYSPVjn4glNAuYHH6O9FL5omT0ooqyxXfVNQt0rguaYhh95G6BvtOFdEPiBdSMHlTIeoBoEOxN95Ktj4Gqhjwu0fX9bbC4KcYOWcMEcprBk8NDRKF9lzuzEGlBlWdyAR4bHoxaUpQiNqiM8Jf3Jobqxglx/L8SOrO0UaBeF/DFxBRy98kb9MpBVPyw88V1/vI6XepGY07tJy9yHfIbBWoZ5/AMTe3/fvYdye41q1mg6zL9G2I4lik4S0fg7fmyG7LACQLX98aZ57OG7V1hoT0/Ww1Z0an5C0xwtlB1a067lsCdm6/Zod9gs+5VJ2Bu2HZX5ms1VvKdSsUtuY4Xnh2PXzTCXI/Va3bJYX4ldolX485Ol/0FL/JMW5bgmfq1DOse1Iu7hCweRJu0Sn7T6ItPgb5HcKNA+414wjXyfeGpE2cdstx44h4vHkxmmTx7FMmSO0X69sHKrJFDTnYCB1KIRPSiSp6sgLG76spDeRMeyeV3FaltI/mfQTVklFLLSl/kkJYq+WPRKkmZ/Mm11cjuTZ6utO3XSfFQ1lU2OfyTLD0TC/Od3ZHaK98eeZ6x9u+bX+fP7zryM9GNaRXaf6T7k8MK+WFo6n8XKw6jkIcLcAnegirUYREW1X8HAH9jSTU=); True BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzElk1sG0UUx/ftbrKTl5i4Q2m2qwpNTUFuxLqz4xjl4xA3p6oHqJAscUvW8Tre1tm1vBucwiWgHhAtDgoIlAAKX4eqAokLEeKE6CUgDjkhTqiqFNGLUcshvQFabxxQ0mPivoNn/N7Ovv/7vbfS4CkCSdCBQRpmoAI1WAJ4C+BTgJsAdKAdlaPoKBjvDxKS7DEaqJF3Wgn9/pOokbsfgr6WR5VcbyVQJR9tJVEj77YS+ldTqJHrq6A/mECNNFsJ/fcJVMn2MqBGbnSOL8dPquTnzwAV8o+NKtnYSqJC3nRQI9sfg/7nBEqokL+qqXPJTTfdqvKd4qXm5/A2yNfcFZB3imsg/3H+FgzcugnbXwx+c6Hp3nDvwDV3irTlQx6+l8/kuOBZzrMWz5oWz/GcJSzOhZnjIic4tzjnYlOGLbn/rvxeAo9jn6FhT5qQTxopDXtQMbMBXQE6Y9eq034tZIKLF0w+ZorRcTZbsb05p8T8OrNLJafEildZWHFY3Q/t0PU9Fjh2fbbC0oHjsGDeDR2zVAvMTtiMw5nLge+dNTL4DD2NiVQ/9olYQrOAyeEnSC+VL0pGL6ooW3xXXbNA57ugKYbRR24X6OtdSDcknkLN6EGFrAeIBsHedC/Z+gCoasjjEl3f3waLm2LskDVMIKcZPDk8RBTad7kzC5EWVHkmF+Cx4cGoJUUpYoPKCH92b2KobpwQx/8roTNLGwXqdQFfTEwhtx++RK8cRMUPO19c5y8v0qVuNObUfvIi1yG/UaCWcQ7P0NT+72ffkexes5oFui7TvyGGY5mCs3QE3l4ouSELnCBwfW+ceT6r294VFtoLc5WQFZ2q32CCs0bFrTrtWgJ3fqFqh36dzbmvOgFzw7a7vFCtslnfKZfdWdfxwrPj8YtGmOuxWtWedZhfjl3i+biz0yW/4UWeacsSPFO7mmHdg3pxl5DFg2iTVslvGn36EdD3CG4UaL8RT7hGvi08cuKsQ5YbT9yDxYPJLJNnjyJZcqdIXztYmTVyyMlO4EAKkYheVMnDFTB2V125J2/Cfbn0hiK1bST/I6iGjFJqWemLHNJSOX8sWiUpkz+5thrZT5Ony237dVLck3WVTQ7/IEuPxcJ8Z3ek9tzXR55nrP378pf587uO/Ex0ZVqF9h/pzuSwQr4bmvrfzYrDKOThAlyCV6ACNViERfXfAQDkPUl2).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Lobster Stew (made by cooks; about 12 silver); Potion: Major Mana Potion (made by alchemists; about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of Holy Power (made by alchemists; about 45 silver), Greater Mageblood Elixir (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold), Elixir of Shadow Power (about 2 gold), Greater Arcane Elixir (made by alchemists; about 1 gold), Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Cerebral Cortex Compound (a Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind)); Main hand: Wizard Oil (made by enchanters; about 57 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

## Other builds of this spec

- [Discipline/Holy — Smite](../research/raid/builds/smite-discipline-raid.md) (31/17/3, 653 DPS in a full raid) — [open the talent tree](https://talentsforever.com/priest/60/505235231030001001-30505101002-3-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-10 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

