# Smite Priest — Raid (group)

[Priest](../README.md) > [Raid (group)](README.md) > Smite

*Smite and Holy Fire beside the priest's Shadow spells (Shadow Word: Pain, Mind Blast, Shadow Word: Death), on talents from all three trees.* (a hybrid: Discipline/Holy).

**[Smite — Raid](../research/raid/builds/smite-open-raid.md)** (17/17/17) — [open the talent tree](https://talentsforever.com/priest/60/50203003103-10505121002-502520010002-12)

**Points with no effect on a boss:** **Blessed Recovery** (2), **Holy Nova** (1; on trash: causes an explosion of holy light around the caster, causing 26 to 30 Holy damage to all enemy targets within 10 yards and healing all party members within 10 yards for 49 to 57), **Inspiration** (1) and **Twilight Focus** (1) are tier points for **Searing Light**; **Spirit Tap** (2) is a tier point for **Shadow Weaving**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Discipline/Holy — Smite), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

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

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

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

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Discipline | 17 | Power in Light 5, Twin Disciplines 2, Holy Precision 3, Mental Agility 3, Inner Focus 1, Meditation 3 |
| Holy | 17 | Holy Specialization 5, Divine Fury 5, Holy Nova 1 (tier point: needed to reach Searing Light), Blessed Recovery 2 (tier point: needed to reach Searing Light), Inspiration 1 (tier point: needed to reach Searing Light), Searing Light 2, Twilight Focus 1 (tier point: needed to reach Searing Light) |
| Shadow | 17 | Shadow Focus 5, Improved Mind Blast 5, Improved Shadow Word: Pain 2, Mind Flay 1, Shadow Weaving 2, Spirit Tap 2 (tier point: needed to reach Shadow Weaving) |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-03 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 678 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 589 | - |
| True Pre-BiS | 678 | +15.1% over Easy Pre-BiS |
| True BiS | 680 | +15.5% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.6.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149) | quest: Falrin's Vendetta | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412) | Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388) | Postmaster Malown, Stratholme, about 23% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP** | battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Second Wind](https://www.wowhead.com/forever/item=11819) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904) | quest: It's Dangerous to Go Alone | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.6% less<br>dungeon, Magistrate Barthilas, Stratholme | [Dreadmist Mask](https://www.wowhead.com/forever/item=16698), about 1.5% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about the same<br>Cannon Master Willey, Stratholme, about 20% a run | [Archlight Talisman](https://www.wowhead.com/forever/item=15856), about the same as the 2nd<br>quest: Hidden Treasures | Pyrite x4, Rosecap x4 |
| Shoulders | [Kentic Amice](https://www.wowhead.com/forever/item=11624), about 0.1% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Rotgrip Mantle](https://www.wowhead.com/forever/item=17732), about the same as the 2nd<br>dungeon, Rotgrip, Maraudon | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 0.1% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.4% less (loses The Postmaster 3-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | [Robes of the Royal Crown](https://www.wowhead.com/forever/item=11924), about 2.2% less (loses The Postmaster 3-piece bonus)<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.5% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.6% less<br>quest: Winterfall Activity | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about the same as the 2nd<br>dungeon, Dark Coffer, Blackrock Depths | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about the same<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Thuzadin Sash](https://www.wowhead.com/forever/item=18740), about 0.3% less<br>dungeon, Nerub'enkan, Stratholme | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.6% less<br>dungeon, The Beast, Blackrock Spire | [The Postmaster's Trousers](https://www.wowhead.com/forever/item=13389), about 1.0% less<br>Postmaster Malown, Stratholme, about 17% a run | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 1.2% less (loses The Postmaster 3-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 1.9% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about 0.7% less (loses The Postmaster 3-piece bonus)<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about 0.5% less<br>quest: Holy Bologna: What the Light Won't Tell You | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about 0.3% less<br>quest: Holy Bologna: What the Light Won't Tell You | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Mastersmith's Hammer](https://www.wowhead.com/forever/item=18048), about 0.5% less<br>Goraluk Anvilcrack, Blackrock Spire, about 22% a run | [Hammer of the Fallen Thane](https://www.wowhead.com/forever/item=227935), about the same as the 2nd<br>quest: A Thane's Gratitude (Alliance) | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about the same<br>Pusillin, Dire Maul, about 21% a run | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.2% less<br>dungeon, Baron Rivendare, Stratholme | [Lethtendris's Wand](https://www.wowhead.com/forever/item=18301), about the same as the 2nd<br>dungeon, Lethtendris, Dire Maul | - |

*Hit: spells 1% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149) | quest: Falrin's Vendetta | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412) | Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) | Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388) | Postmaster Malown, Stratholme, about 23% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP** | battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) | Postmaster Malown, Stratholme, about 14% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) | Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Second Wind](https://www.wowhead.com/forever/item=11819) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904) | quest: It's Dangerous to Go Alone | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.6% less<br>dungeon, Magistrate Barthilas, Stratholme | [Dreadmist Mask](https://www.wowhead.com/forever/item=16698), about 1.5% less<br>dungeon, Darkmaster Gandling, Scholomance | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about the same<br>Cannon Master Willey, Stratholme, about 20% a run | [Conqueror's Pendant](https://www.wowhead.com/forever/item=270126), about the same as the 2nd<br>quest: Operation: Death to Angerforge | Pyrite x4, Rosecap x4 |
| Shoulders | [Kentic Amice](https://www.wowhead.com/forever/item=11624), about 0.1% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Rotgrip Mantle](https://www.wowhead.com/forever/item=17732), about the same as the 2nd<br>dungeon, Rotgrip, Maraudon | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 0.1% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.4% less (loses The Postmaster 3-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | [Robes of the Royal Crown](https://www.wowhead.com/forever/item=11924), about 2.2% less (loses The Postmaster 3-piece bonus)<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Wrist | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about 0.5% less<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.6% less<br>quest: Winterfall Activity | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about the same as the 2nd<br>dungeon, Dark Coffer, Blackrock Depths | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about the same<br>battleground (The Defilers, Honored), The Defilers reputation | [Thuzadin Sash](https://www.wowhead.com/forever/item=18740), about 0.3% less<br>dungeon, Nerub'enkan, Stratholme | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.6% less<br>dungeon, The Beast, Blackrock Spire | [The Postmaster's Trousers](https://www.wowhead.com/forever/item=13389), about 1.0% less<br>Postmaster Malown, Stratholme, about 17% a run | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 1.2% less (loses The Postmaster 3-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 1.9% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Advisor's Ring](https://www.wowhead.com/forever/item=19518) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Advisor's Ring](https://www.wowhead.com/forever/item=19518) **PvP**, about 0.7% less (loses The Postmaster 3-piece bonus)<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd (loses The Postmaster 3-piece bonus)<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about 0.5% less<br>quest: Holy Bologna: What the Light Won't Tell You | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about 0.3% less<br>quest: Holy Bologna: What the Light Won't Tell You | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Mastersmith's Hammer](https://www.wowhead.com/forever/item=18048), about 0.5% less<br>Goraluk Anvilcrack, Blackrock Spire, about 22% a run | [Elderwild Construction Hammer](https://www.wowhead.com/forever/item=281586), about the same as the 2nd<br>quest: Head Scratcher | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), about the same<br>Pusillin, Dire Maul, about 21% a run | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.2% less<br>dungeon, Baron Rivendare, Stratholme | [Lethtendris's Wand](https://www.wowhead.com/forever/item=18301), about the same as the 2nd<br>dungeon, Lethtendris, Dire Maul | - |

*Hit: spells 1% (cap 17%).*
*Set bonuses on: The Postmaster (3pc).*
*Set bonus not simulated: The Postmaster (2 pieces): Increases run speed by 8%.*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.9.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001) | auction house | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** (Alliance; Horde: [its own copy](https://www.wowhead.com/forever/item=20220), the same name and stats) | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Virtuous Crown](https://www.wowhead.com/forever/item=226947), about 1.1% less<br>Tier 0.5 chain, sold by Deliana | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.5% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Virtuous Robe](https://www.wowhead.com/forever/item=226945), about 0.7% less<br>Tier 0.5 chain, sold by Deliana | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | Stratholme Holy Water x5, Frayed Abomination Stitching x2 |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.6% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Virtuous Skirt](https://www.wowhead.com/forever/item=226946), about 1.1% less<br>Tier 0.5 chain, sold by Deliana | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 1.5% less (loses the Vestments of the Virtuous 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Virtuous Sandals](https://www.wowhead.com/forever/item=226952), about 1.0% less<br>Tier 0.5 chain, sold by Deliana | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about 0.1% less<br>quest: Return to Jereman | [Band of the Damned](https://www.wowhead.com/forever/item=276073), about the same as the 2nd<br>Vectus, Scholomance, about 4.0% a run | - |
| Finger | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about 0.1% less<br>quest: Return to Jereman | [Band of the Damned](https://www.wowhead.com/forever/item=276073), about the same as the 2nd<br>Vectus, Scholomance, about 4.0% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.3% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 1.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001) | auction house | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) (Horde; Alliance: [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), the same stats) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** (Horde; Alliance: [its own copy](https://www.wowhead.com/forever/item=20069), the same name and stats) | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Virtuous Crown](https://www.wowhead.com/forever/item=226947), about 1.1% less<br>Tier 0.5 chain, sold by Mokvar | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.5% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Virtuous Robe](https://www.wowhead.com/forever/item=226945), about 0.7% less<br>Tier 0.5 chain, sold by Mokvar | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | Stratholme Holy Water x5, Frayed Abomination Stitching x2 |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.6% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Legs | [Virtuous Skirt](https://www.wowhead.com/forever/item=226946), about 1.1% less<br>Tier 0.5 chain, sold by Mokvar | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 1.5% less (loses the Vestments of the Virtuous 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Virtuous Sandals](https://www.wowhead.com/forever/item=226952), about 1.0% less<br>Tier 0.5 chain, sold by Mokvar | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about 0.1% less<br>quest: Return to Jereman | [Band of the Damned](https://www.wowhead.com/forever/item=276073), about the same as the 2nd<br>Vectus, Scholomance, about 4.0% a run | - |
| Finger | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about 0.1% less<br>quest: Return to Jereman | [Band of the Damned](https://www.wowhead.com/forever/item=276073), about the same as the 2nd<br>Vectus, Scholomance, about 4.0% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.3% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 1.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

</details>

</details>

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001) | auction house | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.5% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 0.9% less<br>crafted, Tailoring | [Cultist's Cuffs](https://www.wowhead.com/forever/item=284104), about the same as the 2nd<br>world drop: the auction house | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | Stratholme Holy Water x5, Frayed Abomination Stitching x2 |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.7% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Valconian Sash](https://www.wowhead.com/forever/item=12083), about the same as the 2nd<br>quest: A Taste of Flame | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Ghostweave Pants](https://www.wowhead.com/forever/item=14144), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Feet | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | **Alliance:** [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about 0.5% less<br>quest: Return to Jereman<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about 0.1% less<br>quest: The Princess Saved? | **Alliance:** [Band of the Damned](https://www.wowhead.com/forever/item=276073), about the same as the 2nd<br>Vectus, Scholomance, about 4.0% a run<br>**Horde:** [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Finger | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about 0.1% less<br>quest: Return to Jereman | [Band of the Damned](https://www.wowhead.com/forever/item=276073), about the same as the 2nd<br>Vectus, Scholomance, about 4.0% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | **Alliance:** [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.3% less<br>Blazeroar, Alcaz Prison, about 33% a run | **Alliance:** [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 1.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.2.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Virtuous Crown](https://www.wowhead.com/forever/item=226947), about 1.1% less<br>Tier 0.5 chain, sold by Deliana | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.5% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Virtuous Robe](https://www.wowhead.com/forever/item=226945), about 0.7% less<br>Tier 0.5 chain, sold by Deliana | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | Stratholme Holy Water x5, Frayed Abomination Stitching x2 |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.6% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 1.5% less (loses the Vestments of the Virtuous 6-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.3% less<br>auction house | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same<br>auction house | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.3% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 1.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Mokvar | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Virtuous Crown](https://www.wowhead.com/forever/item=226947), about 1.1% less<br>Tier 0.5 chain, sold by Mokvar | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.5% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Virtuous Robe](https://www.wowhead.com/forever/item=226945), about 0.7% less<br>Tier 0.5 chain, sold by Mokvar | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | Stratholme Holy Water x5, Frayed Abomination Stitching x2 |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.6% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Legs | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 1.5% less (loses the Vestments of the Virtuous 6-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.3% less<br>auction house | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same<br>auction house | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.3% less<br>Blazeroar, Alcaz Prison, about 33% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 1.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*

</details>

</details>

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Virtuous Gown](https://www.wowhead.com/forever/item=226960) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Virtuous Hands](https://www.wowhead.com/forever/item=226958) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Holy Power](https://www.wowhead.com/forever/spell=1213622) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Virtuous Leggings](https://www.wowhead.com/forever/item=226956) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Lady Maye's Pendant](https://www.wowhead.com/forever/item=14558), about the same as the 2nd<br>world drop: the auction house | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.5% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 0.9% less<br>crafted, Tailoring | [Cultist's Cuffs](https://www.wowhead.com/forever/item=284104), about the same as the 2nd<br>world drop: the auction house | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | Stratholme Holy Water x5, Frayed Abomination Stitching x2 |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.7% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Valconian Sash](https://www.wowhead.com/forever/item=12083), about the same as the 2nd<br>quest: A Taste of Flame | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.6% less (loses the Vestments of the Virtuous 6-piece bonus)<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Ghostweave Pants](https://www.wowhead.com/forever/item=14144), about 1.9% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | - |
| Feet | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about 2.1% less (loses the Vestments of the Virtuous 6-piece bonus)<br>crafted, Tailoring | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Vestments of the Virtuous 6-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.3% less<br>auction house | **Alliance:** [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same<br>auction house | [Jereman's Bauble](https://www.wowhead.com/forever/item=275738), about the same as the 2nd<br>quest: Return to Jereman | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.7% less<br>Blazeroar, Alcaz Prison, about 33% a run | **Alliance:** [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about 0.3% less<br>Blazeroar, Alcaz Prison, about 33% a run | **Alliance:** [Second Wind](https://www.wowhead.com/forever/item=11819), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 1.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc), Vestments of the Virtuous (4pc), Vestments of the Virtuous (6pc).*
*Set bonus not simulated: Vestments of the Virtuous (5 pieces): an effect the simulator does not play*
*Currency: 200 Tarnished Undermine Reals.*
*1 of the 11 sets here is a close call: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzElkFoHGUUx+fNTHa/vKRm+1mb6VDk61pluzjbb77NSpIeMu2p9KBFWPAiyezubHbaycyyMzGpXlKoUCRsJKLYikTUQylEvRjEk1qECAVzEo9FEHsptDmkB0VkdrJRkh6T9R1mvn2Pt+//fu8NfHicQAY0YJCDKWhAExYArgN8AnALgA52onIcHQV9aYiQTJ/ewjT5cxW0h09jmry9CtpHFqpk8UtAlXyxBJgidxvaFmCafP8uaI/OoEJ+nEaVLL8fxzbrcaJCfm6gQjbix9UKquSv1Tj9+mYGU2RxRvvQwhRZeF17EGdvetnTmXU398DjW5WL7U/hHZCvucsgb1VugvzH2dswePsW/P7Z0Ffn2+6iew+uuedIRzlY8K18ssQFL3JeNHnRMHmJl0xhci6MEhclwbnJORfrMmzIA7/J7x3CI9ivp7EvR8jHc9k09qFiFEO6DHTKbnqTQTNigouXDD5miNFxVm3Y/rRTY0GL2bWaU2OVKyxqOKwVRHbkBj4LHbtVbbBc6DgsnHEjx6g1Q6MbNpJw4VIY+Kf0Aj5HT+Ch7AD2i0RCu4yZ/FMkReULkp5CFWWTb6trl+lMDzQlMPrJnTJ9qwflhsUzmNb7UCErIaJOMJVLkY0PgKq6PC7Rld1jMLkhxvZZwxnktIDH8sNEof2XursQa0GVF0ohHs4PxSOpSDEbVEb48zsbQzX9qDjybwvdXVorU78H+BJiCrnz+BV6eS8qvt/1kj7vvkwXejGY47vJi1KX/FqZmvppPEmzu7+fXSnFnWG1y3RFpn9DAsc0BGe5GLw9W3MjFjph6Ab+OPMD1rL9yyyyZ6cbEas4XjDHBGdzDddzOr2E7sysZ0dBi027bzghc6OOuz7reawaOPW6W3UdPzo1nvzRCHN91vTsqsOCeuISLyaTnawFc37smTRNwQvNKwXWO6gXtgmZPIwPOZX8mqbPPgH6DsG1Mh3Qkw1Pk6/LT9w4c5/lJhv3aH5vMdPgxYMoltmq0Df3dmaO7HOxoziYRSQihSp5vAz69ltT7svr8FCuXVWkjo1YP4Cqyyhll5T+2CEt1K3D8VuSCtaxmzdi+2niRL1jv0yI+7Kmson8d7L0v1hkdU8Hai+sHnidsc7z1c+ts9sOayq+Ld2Azg/p3kReId8Mn/vPpYrDKFhwHi7Ca9CAJszDvPrPABHnRo4=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzElk1sG0UUx/ftbrKTl5i4Q2m2qwpNTUFuxLqz4xjl4xA3p6oHqJAscUvW9jre1tm1vJsmhUtAPSBaHJRKoARQEHCoKpC4ECFOiF5SiUNOiBOqKkX0YtRySG+A1hsHlPSYuO/gGb+3s+//fu+tNHiKQBJ0YJCGGahCHZYA3gf4AuA2AB1oR+UoOgrGrUFCkj3GVdTIh62E/uh51MiDT0Bfy6NKbrQSqJJPt5KokY9aCf2bKdTIjVXQH0+gRpqthP77BKpkexlQIzc7x5fjJxVyz0GF/GOjSja2kqiQ9xzUyPZnoP85gRIq5K9a6lxy0023anyneKn5JXwA8nV3BeSd4hrIf5y/AwN3bsP2V4PfXWi6N937cN2dIm31kIcf5TM5LniW86zFs6bFczxnCYtzYea4yAnOLc652JRhS+5/IN9K4HHsMzTsSRPy+UJKwx5UzGxAV4DO2PXatF8PmeDiNZOPmWJ0nJWqtjfrlJnfYHa57JRZ8RoLqw5r+KEdur7HAsdulKosHTgOC+bc0DHL9cDshM04nLkc+N5ZI4Mv0dOYSPVjn4glNAuYHH6O9FL5omT0ooqyxXfVNQt0rguaYhh95G6BvtOFdEPiBdSMHlTIeoBoEOxN95Ktj4Gqhjwu0fX9bbC4KcYOWcMEcprBk8NDRKF9lzuzEGlBlWdyAR4bHoxaUpQiNqiM8Jf3Jobqxglx/L8SOrO0UaBeF/DFxBRy98kb9MpBVPyw88V1/vI6XepGY07tJy9yHfIbBWoZ5/AMTe3/fvYdye41q1mg6zL9G2I4lik4S0fg7fmyG7LACQLX98aZ57OG7V1hoT0/Ww1Z0an5C0xwtlB1a067lsCdm6/Zod9gs+5VJ2Bu2HZX5ms1VvKdSsUtuY4Xnh2PXzTCXI/Va3bJYX4ldolX485Ol/0FL/JMW5bgmfq1DOse1Iu7hCweRJu0Sn7T6ItPgb5HcKNA+414wjXyfeGpE2cdstx44h4vHkxmmTx7FMmSO0X69sHKrJFDTnYCB1KIRPSiSp6sgLG76spDeRMeyeV3FaltI/mfQTVklFLLSl/kkJYq+WPRKkmZ/Mm11cjuTZ6utO3XSfFQ1lU2OfyTLD0TC/Od3ZHaK98eeZ6x9u+bX+fP7zryM9GNaRXaf6T7k8MK+WFo6n8XKw6jkIcLcAnegirUYREW1X8HAH9jSTU=)
- True BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzElk1sG0UUx/ftbrKTl5i4Q2m2qwpNTUFuxLqz4xjl4xA3p6oHqJAscUvW8Tre1tm1vBucwiWgHhAtDgoIlAAKX4eqAokLEeKE6CUgDjkhTqiqFNGLUcshvQFabxxQ0mPivoNn/N7Ovv/7vbfS4CkCSdCBQRpmoAI1WAJ4C+BTgJsAdKAdlaPoKBjvDxKS7DEaqJF3Wgn9/pOokbsfgr6WR5VcbyVQJR9tJVEj77YS+ldTqJHrq6A/mECNNFsJ/fcJVMn2MqBGbnSOL8dPquTnzwAV8o+NKtnYSqJC3nRQI9sfg/7nBEqokL+qqXPJTTfdqvKd4qXm5/A2yNfcFZB3imsg/3H+FgzcugnbXwx+c6Hp3nDvwDV3irTlQx6+l8/kuOBZzrMWz5oWz/GcJSzOhZnjIic4tzjnYlOGLbn/rvxeAo9jn6FhT5qQTxopDXtQMbMBXQE6Y9eq034tZIKLF0w+ZorRcTZbsb05p8T8OrNLJafEildZWHFY3Q/t0PU9Fjh2fbbC0oHjsGDeDR2zVAvMTtiMw5nLge+dNTL4DD2NiVQ/9olYQrOAyeEnSC+VL0pGL6ooW3xXXbNA57ugKYbRR24X6OtdSDcknkLN6EGFrAeIBsHedC/Z+gCoasjjEl3f3waLm2LskDVMIKcZPDk8RBTad7kzC5EWVHkmF+Cx4cGoJUUpYoPKCH92b2KobpwQx/8roTNLGwXqdQFfTEwhtx++RK8cRMUPO19c5y8v0qVuNObUfvIi1yG/UaCWcQ7P0NT+72ffkexes5oFui7TvyGGY5mCs3QE3l4ouSELnCBwfW+ceT6r294VFtoLc5WQFZ2q32CCs0bFrTrtWgJ3fqFqh36dzbmvOgFzw7a7vFCtslnfKZfdWdfxwrPj8YtGmOuxWtWedZhfjl3i+biz0yW/4UWeacsSPFO7mmHdg3pxl5DFg2iTVslvGn36EdD3CG4UaL8RT7hGvi08cuKsQ5YbT9yDxYPJLJNnjyJZcqdIXztYmTVyyMlO4EAKkYheVMnDFTB2V125J2/Cfbn0hiK1bST/I6iGjFJqWemLHNJSOX8sWiUpkz+5thrZT5Ony237dVLck3WVTQ7/IEuPxcJ8Z3ek9tzXR55nrP378pf587uO/Ex0ZVqF9h/pzuSwQr4bmvrfzYrDKOThAlyCV6ACNViERfXfAQDkPUl2)

</details>

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The eight core items give most of the gain; the flask alone is worth about 13%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 35% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +12.6% | 2 |
| Major Mana Potion | restores mana, once a pull | +6.7% | 20 |
| Demonic Rune | restores mana (costs some health), once a pull | +3.0% | 20 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.7% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.1% | 26 |
| Elixir of Holy Power | +40 holy damage, 1 hour | +2.0% | 14 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.8% | 8 |
| Elixir of Shadow Power | +40 shadow damage, 1 hour | +1.1% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Major Mana Potion**: Alchemy.
- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Elixir of Holy Power**: Alchemy.
- **Wizard Oil (main hand)**: Enchanting.
- **Elixir of Shadow Power**: Alchemy 250. Maria Lumere in Stormwind sells the recipe, one at a time (Wowhead Forever, read 2026-12-11).

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +0.9% | 14 |
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | +0.8% | 14 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.6% | 14 |

<details>
<summary>Where they come from</summary>

- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 20 × Major Mana Potion
- [ ] 20 × Demonic Rune
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 14 × Elixir of Holy Power
- [ ] 8 × Wizard Oil
- [ ] 14 × Elixir of Shadow Power
- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Greater Mageblood Elixir
- [ ] 14 × Cerebral Cortex Compound (turn-in)

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |
| Sacred Candle | Prayer of Fortitude, Prayer of Spirit and Prayer of Shadow Protection. In Forever each one buffs the whole raid for 1 hour, and a death removes it, so a night of wipes takes about 14 candles a prayer (one an hour, and one after each wipe). |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: -0.1% / -0.2% (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: +0.2% / +0.2% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of Holy Power, Greater Mageblood Elixir, Elixir of Shadow Power, Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of Holy Power, 1 Greater Mageblood Elixir, 1 Elixir of Shadow Power, 1 Greater Arcane Elixir, 1 Elixir of the Mongoose, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of Holy Power, Greater Mageblood Elixir, Elixir of Shadow Power, Greater Arcane Elixir, Elixir of the Mongoose, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Discipline/Holy — Smite](../research/raid/builds/smite-discipline-raid.md) (31/17/3, 653 DPS in a full raid) — [open the talent tree](https://talentsforever.com/priest/60/505235231030001001-30505101002-3-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

