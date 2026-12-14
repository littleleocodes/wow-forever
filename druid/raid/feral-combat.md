# Feral Combat Druid — Raid (group)

[Druid](../README.md) > [Raid (group)](README.md) > Feral Combat

**✅ Recommended** for raid (the best druid spec here, or within 3% of it).

**[Feral Combat — Raid](../research/raid/builds/feral-combat-open-raid.md)** (9/32/10) — [open the talent tree](https://talentsforever.com/druid/60/050022-52000332123012025001-055-12)

**Points with no effect on a boss:** **Furor** (2) and **Thick Hide** (3) are tier points for **Shredding Attacks**.

**Taken for raid utility:** **Feral Charge** (1) is not in the rotation: it is there for its interrupt, which the raid simulator does not measure.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Feral — Cat DPS), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Prowl**, **Dash**.

**Then press the first one that is ready**, top to bottom:

1. **Ravage** when Prowl is active
2. **Ferocious Bite** (timing: see below)
3. **Shifting Power** (timing: see below)
4. **Shred** when Cat Form is active and Clearcasting is active
5. **Rip** when Cat Form is active (timing: see below)
6. **Rake** when Cat Form is active (timing: see below)
7. **Shred** when Cat Form is active (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

A raid cat opens from **Prowl** with **Ravage**, keeps **Rip** and **Rake** bleeding on the boss, turns mana into energy with **Shifting Power**, fills with **Shred** from behind and spends high energy on **Ferocious Bite**. This is the official simulator's own Feral rotation (again since 2026-11-20, when it beat ours by 0.8% on this build; the version of 2026-11-23 is one flat list where the earlier one picked a group by the number of targets and the points in **Blood Frenzy**, and on one boss it presses the same); the conditions it names (the lines marked "timing: see below") are explained here. In a 3-minute raid fight: **Shred** 49 casts, **Shifting Power** 22, **Rake** 19, **Rip** 12, **Ferocious Bite** 7; **Shred** 25% of the damage, white swings 23%, **Rip** 22%, **Rake** 15%.

**Why it works**

- The opener: **Prowl** before the pull and **Dash** to close in, then **Ravage** while still prowling, from behind: 435% weapon damage plus 426, as the tooltip says, and a combo point. The rotation drops **Prowl** instead when the approach is too long for the opener to land.
- **Rip** ("Rip due"): put it back up as soon as it falls off. With this build's 2 points in **Blood Frenzy** and **Shifting Power** that is at 5 combo points, or at 4 when one more **Shred** would not leave the energy for **Rip** on the next global cooldown, and not with under 8 seconds of the fight left. **Rend and Tear** adds 15% to your melee abilities on a bleeding target.
- **Rake** ("Rake due"): keep it on the boss unless it dies within 6 seconds: 76 damage plus 126 over 9 seconds and a combo point, and with **Rip** it keeps the boss bleeding for **Rend and Tear**.
- **Ferocious Bite**: **Predatory Discipline** makes it stop using up your extra energy while still hitting harder for it, so it is your high-energy dump. "Midfight Bite is worthwhile": 4 or more combo points, **Rip** with at least 3 seconds left, and the Bite's energy ("Bite energy is funded"): 75, or 60 at 5 points, or 45 with a Clearcasting proc. When the points and **Rip** are there but the energy is not, **Shred** holds and the energy builds ("Paid builder fits the energy pool"). "Fight-end Bite is worthwhile": at 5 points in the last 8 seconds, where a new **Rip** would not tick out; "Final-global Bite": in the very last second, with 2 or more points.
- **Shifting Power** ("Shifting Power ready"): 55% of your base mana for 40 energy, in **Cat Form** at 53 energy or less, so its 40 energy does not spill over your 100 cap; about 22 casts a fight, so mana is the cat's limit (see the caveats).
- **Shred** goes whenever a Clearcasting proc makes it free, ahead of **Rip** and **Rake** (only the Bites and **Shifting Power** come before it), and is otherwise the filler from behind ("Paid builder fits the energy pool": at 60 energy or more, or under 3 combo points): 1 combo point, 2 on a critical strike with **Blood Frenzy**.
- No powershifting any more: the list stays in **Cat Form**. Forever's **Furor** gives back the energy you left with instead of a flat 40, which does not pay for the global cooldowns of shifting out and back.

**Caveats**

- **Shred** and **Ravage** only work from behind. When the boss faces you, the rotation builds with **Claw** instead ("Claw can replace Shred").
- Mana: **Shifting Power** spends more than half your base mana, so the list leans on a raid's mana buffs and **Innervate** on yourself below 1,400 mana with the fight still going. Without Blessing of Wisdom or Mana Spring (a dungeon group, or alone) you run dry fast; solo, the fight lab found that drinking the mana back costs more time than the energy saves.
- The bear, under Tanking, plays the simulator's own tank list in **Dire Bear Form** on the simulator's own build: **Primal Bite** whenever it is ready; **Lacerate** on every other global cooldown, built to five stacks and refreshed before the five-stack bleed runs out; **Maul** queued with the rage left over, keeping enough for the next **Primal Bite**; **Faerie Fire** and **Demoralizing Roar** kept up when the raid does not supply them. **Lacerate** and **Primal Bite** carry most of the threat (39% and 20% of it in the simulator, **Maul** 30%): a bear without their talents can only queue **Maul**.
- The rotation casts **Ferocious Bite** at rank 5, the rank the simulator's spell data carries.

**When to change it**

- An add that dies within a few seconds: **Ferocious Bite** rather than **Rip**.
- If you pull the boss off the tank, **Cower** (20 energy, 10-second cooldown) lowers your threat by a large amount.
- If you cannot get behind the boss for the opener, skip **Prowl** and open with **Rake**.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Balance | 9 | Genesis 5, Nature's Majesty 2, Nature's Reach 2 |
| Feral Combat | 32 | Ferocity 5, Furor 2 (tier point: needed to reach Shredding Attacks), Shredding Attacks 3, Savage Fury 2, Sharpened Claws 2, Predatory Strikes 3, Predatory Discipline 1, Blood Frenzy 2, Natural Instinct 2, Rend and Tear 5, Shifting Power 1, Feral Charge 1, Thick Hide 3 (tier point: needed to reach Shredding Attacks) |
| Restoration | 10 | Heart of the Wild 5, Naturalist 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-01 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1031 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 926 | - |
| True Pre-BiS | 1031 | +11.3% over Easy Pre-BiS |
| True BiS | 1031 | +11.3% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.1.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124) | quest: Lethtendris's Web | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) *(not obtainable yet, as far as we know: use the 2nd best)* | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP** | battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Bonecrusher](https://www.wowhead.com/forever/item=18420) | quest: The Treasure of the Shen'dralar | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397) | Lord Roccor, Blackrock Depths, about 22% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Ghostshroud](https://www.wowhead.com/forever/item=11925), about 0.4% less<br>dungeon, Chest of The Seven, Blackrock Depths | [Shadowcraft Cap](https://www.wowhead.com/forever/item=16707), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 10% a run | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.5% less<br>dungeon, Immol'thar, Dire Maul | [Sentinel's Medallion](https://www.wowhead.com/forever/item=19538) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Shoulders | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 0.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | [Clouddrift Mantle](https://www.wowhead.com/forever/item=11874), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Ancient Spirit | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.3% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 0.9% less (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Grizzled Pelt](https://www.wowhead.com/forever/item=22274), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: A Better Ingredient | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gloves of the Pathfinder](https://www.wowhead.com/forever/item=21319), about 0.1% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Winterfall Activity | [Blight Leather Gloves](https://www.wowhead.com/forever/item=15708), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: A Final Blow | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.2% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Stormpike Leather Girdle](https://www.wowhead.com/forever/item=19093) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Oilskin Leggings](https://www.wowhead.com/forever/item=9414), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Grimlok, Uldaman | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about 1.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.1% less<br>quest: Mapping the Way Forward | [Ice Barbed Spear](https://www.wowhead.com/forever/item=19106), about the same as the 2nd<br>quest: Korrak the Bloodrager | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198), about 0.6% less<br>Magistrate Barthilas, Stratholme, about 13% a run | not raced | - |

*Hit: melee (main hand) 5.8% of 8%.*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124) | quest: Lethtendris's Web | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP** | battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) *(not obtainable yet, as far as we know: use the 2nd best)* | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Bonecrusher](https://www.wowhead.com/forever/item=18420) | quest: The Treasure of the Shen'dralar | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397) | Lord Roccor, Blackrock Depths, about 22% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Ghostshroud](https://www.wowhead.com/forever/item=11925), about 0.4% less<br>dungeon, Chest of The Seven, Blackrock Depths | [Shadowcraft Cap](https://www.wowhead.com/forever/item=16707), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 10% a run | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.5% less<br>dungeon, Immol'thar, Dire Maul | [Scout's Medallion](https://www.wowhead.com/forever/item=19534) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Shoulders | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 0.6% less (loses the Shadowcraft Armor 5-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about 0.9% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.3% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 0.9% less (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Grizzled Pelt](https://www.wowhead.com/forever/item=22274), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: A Better Ingredient | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gloves of the Pathfinder](https://www.wowhead.com/forever/item=21319), about 0.1% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Winterfall Activity | [Blight Leather Gloves](https://www.wowhead.com/forever/item=15708), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>quest: A Final Blow | - |
| Waist | [Belt of Shadows](https://www.wowhead.com/forever/item=260196), about 0.1% less<br>quest: Vek'zol | [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 0.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Oilskin Leggings](https://www.wowhead.com/forever/item=9414), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Grimlok, Uldaman | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about 1.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.1% less<br>quest: The Dark Crystal | [Ice Barbed Spear](https://www.wowhead.com/forever/item=19106), about the same as the 2nd<br>quest: The Legend of Korrak | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198), about 0.6% less<br>Magistrate Barthilas, Stratholme, about 13% a run | not raced | - |

*Hit: melee (main hand) 5.8% of 8%.*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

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
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about 1.3% less<br>Tier 0.5 chain, sold by Deliana | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 0.1% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Feralheart Pauldrons](https://www.wowhead.com/forever/item=226798), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Feralheart Tunic](https://www.wowhead.com/forever/item=226795), about 1.4% less<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.2% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Feralheart Wristguards](https://www.wowhead.com/forever/item=226796), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 0.3% less<br>crafted, Leatherworking | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 0.3% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd<br>world drop: the auction house | - |
| Feet | [Feralheart Treads](https://www.wowhead.com/forever/item=226803), about 0.3% less<br>Tier 0.5 chain, sold by Deliana | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.2% less<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)*, about 0.2% less<br>crafted, Blacksmithing | [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | Righteous Orb x2 |
| Ranged/relic | [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about 1.3% less<br>Tier 0.5 chain, sold by Mokvar | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 0.1% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Feralheart Pauldrons](https://www.wowhead.com/forever/item=226798), about 0.5% less<br>Tier 0.5 chain, sold by Mokvar | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Feralheart Tunic](https://www.wowhead.com/forever/item=226795), about 1.4% less<br>Tier 0.5 chain, sold by Mokvar | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.2% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Feralheart Wristguards](https://www.wowhead.com/forever/item=226796), about the same as the 2nd<br>Tier 0.5 chain, sold by Mokvar | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 0.3% less<br>crafted, Leatherworking | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 0.3% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd<br>world drop: the auction house | - |
| Feet | [Feralheart Treads](https://www.wowhead.com/forever/item=226803), about 0.3% less<br>Tier 0.5 chain, sold by Mokvar | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about 0.2% less<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)*, about 0.2% less<br>crafted, Blacksmithing | [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | Righteous Orb x2 |
| Ranged/relic | [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) *(not obtainable yet, as far as we know: use the 2nd best)* | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Blue Suede Hat](https://www.wowhead.com/forever/item=252482), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 0.9% less (loses the Feralheart Raiment 4-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.0% less<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 0.9% less (loses the Feralheart Raiment 4-piece bonus)<br>auction house | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd<br>quest: Deadliest Catch (Alliance) or Deadliest Catch (Horde) | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less<br>world drop: the auction house | [Traveler's Leggings](https://www.wowhead.com/forever/item=8300), about 0.8% less<br>auction house | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Sandstalker Ankleguards](https://www.wowhead.com/forever/item=12470), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>dungeon, Zerillis, Zul'Farrak | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.2% less<br>quest: Blackmaw Reclamation | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without Blacksmithing:* [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about the same as the 2nd<br>quest: Mapping the Way Forward (Alliance) or The Dark Crystal (Horde) | Righteous Orb x2 |
| Ranged/relic | [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.9.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about 1.3% less<br>Tier 0.5 chain, sold by Deliana | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.2% less<br>Onyxia's Lair, quest: Celebrating Good Times | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 0.1% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP**, about 0.7% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Feralheart Tunic](https://www.wowhead.com/forever/item=226795), about 1.4% less<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.2% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Feralheart Wristguards](https://www.wowhead.com/forever/item=226796), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 0.3% less<br>crafted, Leatherworking | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 0.3% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd<br>world drop: the auction house | - |
| Feet | [Feralheart Treads](https://www.wowhead.com/forever/item=226803), about 0.3% less<br>Tier 0.5 chain, sold by Deliana | [Grovekeeper Sandals](https://www.wowhead.com/forever/item=273891), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.2% less<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)*, about 0.2% less<br>crafted, Blacksmithing | [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | Righteous Orb x2 |
| Ranged/relic | [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about 1.3% less<br>Tier 0.5 chain, sold by Mokvar | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.2% less<br>Onyxia's Lair, quest: For All To See | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 0.1% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.7% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Feralheart Tunic](https://www.wowhead.com/forever/item=226795), about 1.4% less<br>Tier 0.5 chain, sold by Mokvar | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.2% less (loses the Feralheart Raiment 4-piece bonus)<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Feralheart Wristguards](https://www.wowhead.com/forever/item=226796), about the same as the 2nd<br>Tier 0.5 chain, sold by Mokvar | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 0.3% less<br>crafted, Leatherworking | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 0.3% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd<br>world drop: the auction house | - |
| Feet | [Feralheart Treads](https://www.wowhead.com/forever/item=226803), about 0.3% less<br>Tier 0.5 chain, sold by Mokvar | [Grovekeeper Sandals](https://www.wowhead.com/forever/item=273891), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about 0.2% less<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)*, about 0.2% less<br>crafted, Blacksmithing | [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | Righteous Orb x2 |
| Ranged/relic | [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) *(not obtainable yet, as far as we know: use the 2nd best)* | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 1.5% less (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.2% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Grovekeeper Mantle](https://www.wowhead.com/forever/item=273890), about 0.8% less (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.0% less<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 0.9% less (loses the Feralheart Raiment 4-piece bonus)<br>auction house | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>quest: Lethtendris's Web (Alliance) or Lethtendris's Web (Horde) | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Grovekeeper Mitts](https://www.wowhead.com/forever/item=273889), about the same as the 2nd<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less<br>world drop: the auction house | [Grovekeeper Kilt](https://www.wowhead.com/forever/item=273888), about the same as the 2nd<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Feet | [Grovekeeper Sandals](https://www.wowhead.com/forever/item=273891), about 0.5% less (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.2% less<br>quest: Blackmaw Reclamation | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without Blacksmithing:* [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about the same as the 2nd<br>quest: Mapping the Way Forward (Alliance) or The Dark Crystal (Horde) | Righteous Orb x2 |
| Ranged/relic | [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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)
- True BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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)

</details>

> **Note**
>
> 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one Thistle Tea each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 45% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.8% | 14 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +2.0% | 14 |
| Juju Power | +30 Strength, 30 min | +2.0% | 18 |
| Dense Weightstone (main hand) | +8 weapon damage, 30 min | +1.9% | 8 |
| Thistle Tea | restores energy, once a pull | +1.7% | 20 |
| Flank au Poivre | +20 Agility (Well Fed), 15 min | +1.5% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.1% | 34 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Ground Scorpok Assay**: A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.
- **Dense Weightstone (main hand)**: Blacksmithing.
  Dense Sharpening Stone instead, if your main hand weapon is a blade (sword, axe, dagger or polearm): it does not fit this set's The Unstoppable Force. Not raced.
- **Thistle Tea**: Cooking.
- **Flank au Poivre**: Cooking. The recipe drops in Mount Hyjal.
- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Mighty Rage Potion | +60 Strength and rage, 20 sec, once a pull | +1.0% | 20 |
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.4% | 34 |

<details>
<summary>Where they come from</summary>

- **Mighty Rage Potion**: Alchemy.
- **Dragonbreath Chili**: Cooking.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Distilled Wisdom | +2,000 maximum mana, 2 hours | about 0 | 2 |

<details>
<summary>Where they come from</summary>

- **Flask of Distilled Wisdom**: Alchemy. The recipe drops from Grand Crusader Dathrohan in Stratholme, or Pix Xizzix sells it.

</details>

### Shopping list for one raid night

- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Ground Scorpok Assay (turn-in)
- [ ] 18 × Juju Power (turn-in)
- [ ] 8 × Dense Weightstone
- [ ] 20 × Thistle Tea
- [ ] 26 × Flank au Poivre
- [ ] 34 × Juju Might (turn-in)
- [ ] 20 × Mighty Rage Potion
- [ ] 34 × Dragonbreath Chili

Optional (marginal or about 0 in the model):

- [ ] 2 × Flask of Distilled Wisdom

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |
| Wild Thornroot | Gift of the Wild |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Kreeg's Stout Beatdown added: about 0 / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Distilled Wisdom, 1 Elixir of the Mongoose, 4 Flank au Poivre, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 Ground Scorpok Assay, 2 Dense Weightstone (main hand).
  - Per boss pull: 1 each of Mighty Rage Potion, Thistle Tea.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Flank au Poivre, Dragonbreath Chili, Juju Power, Juju Might, Ground Scorpok Assay.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Tanking

<details>
<summary>The bear tank build, its tank value, how it was checked, and its three gear lists</summary>

**[Feral Combat — Raid tank](../research/raid/builds/feral-combat-bear-preset-tank.md)** (9/32/10) — [open the talent tree](https://talentsforever.com/druid/60/050022-5023030212310112501-055-12)

Tank value 1.99: this build's threat and damage taken against the hand-written bear build (7/35/9) (= 1.00) in the same True Pre-BiS gear; this build: threat 2555 a second, damage taken 428 a second. A class's tank value compares builds of that class only. The reference is a weak bear build, so the 1.99 says this build is about twice as good as it, not as other classes' tanks.

**How this pick was checked:** a short check on 2026-11-22 (the simulator's build; every one-move and chain-move neighbour raced in a full raid, two rounds; it found +1.76% in 2 moves, above the 0.5% bar: a full search follows) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

**This build in each list's set** (tank value against the page's reference build, the page setting, 10,000 fights on two seeds; True Pre-BiS is the page's tank value):

| List | Tank value | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 1.81 | - |
| True Pre-BiS | 1.99 | +9.7% over Easy Pre-BiS |
| True BiS | 1.96 | +8.1% over Easy Pre-BiS; 1.5% below True Pre-BiS |

*True BiS: both sets were chosen on the earlier simulator version, 03b1a2c, and measured again on the current one, which moved them unevenly; they are made again with the raids' loot.*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.4.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963) | The Beast, Blackrock Spire, about 17% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) |
| Finger | [Thrall's Resolve](https://www.wowhead.com/forever/item=12544) *(Horde only)* | quest: The Princess Saved? | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP** *(Horde only)* | battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) *(Horde only)* | quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Tuskblade Halberd](https://www.wowhead.com/forever/item=280059) | Bonesnout the Unbroken, Blackmaw Hold, about 32% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198) | Magistrate Barthilas, Stratholme, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same<br>The Unforgiven, Stratholme, about 19% a run | [Ghostshroud](https://www.wowhead.com/forever/item=11925), about 0.9% less tank value<br>dungeon, Chest of The Seven, Blackrock Depths | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same<br>quest: Falrin's Vendetta | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.4% less tank value<br>dungeon, Immol'thar, Dire Maul | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 0.1% less tank value<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about 0.4% less tank value<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Phantasmal Cloak](https://www.wowhead.com/forever/item=18689), about the same<br>dungeon, Jandice Barov, Scholomance | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less tank value<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | - |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721), about 0.1% less tank value<br>General Drakkisath, Blackrock Spire, about 9.9% a run | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about 0.5% less tank value<br>dungeon, Solakar Flamewreath, Blackrock Spire | Thick Leather x5, Silken Thread |
| Wrist | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about the same<br>The Beast, Blackrock Spire, about 21% a run | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd<br>quest: Lethtendris's Web (Alliance) or Lethtendris's Web (Horde) | - |
| Hands | [Panic Hands](https://www.wowhead.com/forever/item=260211), about 0.6% less tank value<br>quest: Deadliest Catch (Alliance) or Deadliest Catch (Horde) | [Gloves of the Pathfinder](https://www.wowhead.com/forever/item=21319), about the same as the 2nd<br>quest: Winterfall Activity | Thick Leather x5, Silken Thread |
| Waist | **Alliance:** [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.2% less tank value<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Leather Girdle](https://www.wowhead.com/forever/item=20190) **PvP**, about 0.2% less tank value<br>battleground (The Defilers, Honored), The Defilers reputation | **Alliance:** [Highlander's Lizardhide Girdle](https://www.wowhead.com/forever/item=20046) **PvP**, about 1.2% less tank value<br>battleground (The League of Arathor, Honored), The League of Arathor reputation<br>**Horde:** [Defiler's Lizardhide Girdle](https://www.wowhead.com/forever/item=20171) **PvP**, about 1.2% less tank value<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | **Alliance:** [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about 1.0% less tank value<br>quest: Saving Sharpbeak<br>**Horde:** [Warstrife Leggings](https://www.wowhead.com/forever/item=11821), about 1.0% less tank value<br>General Angerforge, Blackrock Depths, about 15% a run | **Alliance:** [Warstrife Leggings](https://www.wowhead.com/forever/item=11821), about the same as the 2nd<br>General Angerforge, Blackrock Depths, about 15% a run<br>**Horde:** [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 9.2% a run | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.8% less tank value<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about 1.1% less tank value<br>dungeon, Halycon, Blackrock Spire | Thick Leather x5, Silken Thread |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.2% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.2% less tank value<br>quest: Blackmaw Reclamation | **Alliance:** [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation<br>**Horde:** [Ouroboros Ring](https://www.wowhead.com/forever/item=260216), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same<br>quest: Blackmaw Reclamation | **Alliance:** [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation<br>**Horde:** [Ouroboros Ring](https://www.wowhead.com/forever/item=260216), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less tank value<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 1.1% less tank value<br>quest: The Treasure of the Shen'dralar | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about the same as the 2nd<br>quest: Mapping the Way Forward (Alliance) or The Dark Crystal (Horde) | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.0% less tank value<br>Lord Roccor, Blackrock Depths, about 22% a run | not raced | - |

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.4.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP** *(Alliance only)* | battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cloak of Warding](https://www.wowhead.com/forever/item=18413) | crafted, Tailoring | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** *(Alliance only)* | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Feet | [Highlander's Leather Boots](https://www.wowhead.com/forever/item=20052) **PvP** *(Alliance only)* | battleground (The League of Arathor, Revered), The League of Arathor reputation | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Finger | [Thrall's Resolve](https://www.wowhead.com/forever/item=12544) *(Horde only)* | quest: The Princess Saved? | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) *(Horde only)* | quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198) | Magistrate Barthilas, Stratholme, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.2% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.1% less tank value<br>quest: In Dreams | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.4% less tank value<br>dungeon, Immol'thar, Dire Maul | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.1% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.8% less tank value<br>battleground (The Defilers, Exalted), The Defilers reputation | **Alliance:** [Highlander's Lizardhide Shoulders](https://www.wowhead.com/forever/item=20060) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about 1.1% less tank value<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Stoneskin Gargoyle Cape](https://www.wowhead.com/forever/item=13397), about the same as the 2nd<br>Stonespine, Stratholme, about 34% a run | - |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.7% less tank value<br>crafted, Leatherworking | [Feralheart Armor](https://www.wowhead.com/forever/item=226804), about 1.1% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.4% less tank value<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd<br>quest: Lethtendris's Web (Alliance) or Lethtendris's Web (Horde) | - |
| Hands | **Alliance:** [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 1.5% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 1.5% less tank value<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.7% less tank value<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.5% less tank value<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Shifter's Belt](https://www.wowhead.com/forever/item=272396), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.2% less tank value<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 1.2% less tank value<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about the same as the 2nd<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | **Alliance:** [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.8% less tank value<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run<br>**Horde:** [Defiler's Leather Boots](https://www.wowhead.com/forever/item=20186) **PvP**, about 0.8% less tank value<br>battleground (The Defilers, Revered), The Defilers reputation | **Alliance:** [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about the same as the 2nd<br>Rattlegore, Scholomance, about 17% a run<br>**Horde:** [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.1% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about 0.1% less tank value<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.1% less tank value<br>quest: Blackmaw Reclamation | **Alliance:** [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | **Alliance:** [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275), about the same<br>quest: Saving Sharpbeak<br>**Horde:** [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | **Alliance:** [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run<br>**Horde:** [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Tuskblade Halberd](https://www.wowhead.com/forever/item=280059), about the same<br>Bonesnout the Unbroken, Blackmaw Hold, about 32% a run | [Thunderstrike](https://www.wowhead.com/forever/item=17223), about 0.5% less tank value<br>crafted | Righteous Orb x2 |
| Ranged/relic | [Enraged Idol](https://www.wowhead.com/forever/item=272428), about 0.6% less tank value<br>Pix Xizzix, for Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about the same as the 2nd<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Currency: 125 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.4. Here it differs from True Pre-BiS outside the raid slots, in Legs (Grovekeeper Leggings): the True BiS make chose it with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP** *(Alliance only)* | battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cloak of Warding](https://www.wowhead.com/forever/item=18413) | crafted, Tailoring | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** *(Alliance only)* | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Grovekeeper Leggings](https://www.wowhead.com/forever/item=273896) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Feet | [Highlander's Leather Boots](https://www.wowhead.com/forever/item=20052) **PvP** *(Alliance only)* | battleground (The League of Arathor, Revered), The League of Arathor reputation | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Finger | [Thrall's Resolve](https://www.wowhead.com/forever/item=12544) *(Horde only)* | quest: The Princess Saved? | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) *(Horde only)* | quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198) | Magistrate Barthilas, Stratholme, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.2% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.1% less tank value<br>quest: In Dreams | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Grovekeeper Mantle](https://www.wowhead.com/forever/item=273890), about 0.4% less tank value<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.1% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Defiler's Leather Shoulders](https://www.wowhead.com/forever/item=20194) **PvP**, about 0.8% less tank value<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Stoneskin Gargoyle Cape](https://www.wowhead.com/forever/item=13397), about the same as the 2nd<br>Stonespine, Stratholme, about 34% a run | - |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.7% less tank value<br>crafted, Leatherworking | [Feralheart Armor](https://www.wowhead.com/forever/item=226804), about 1.1% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.4% less tank value<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd<br>quest: Lethtendris's Web (Alliance) or Lethtendris's Web (Horde) | - |
| Hands | **Alliance:** [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 1.5% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP**, about 1.5% less tank value<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.7% less tank value<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.5% less tank value<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Shifter's Belt](https://www.wowhead.com/forever/item=272396), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Grovekeeper Kilt](https://www.wowhead.com/forever/item=273888), about 0.8% less tank value<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | **Alliance:** [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.2% less tank value<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Outrider's Leather Pants](https://www.wowhead.com/forever/item=22740) **PvP**, about 1.2% less tank value<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Grovekeeper Sandals](https://www.wowhead.com/forever/item=273891), about 0.6% less tank value<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | **Alliance:** [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about the same as the 2nd<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run<br>**Horde:** [Defiler's Leather Boots](https://www.wowhead.com/forever/item=20186) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Revered), The Defilers reputation | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.1% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about 0.1% less tank value<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.1% less tank value<br>quest: Blackmaw Reclamation | **Alliance:** [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | **Alliance:** [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275), about the same<br>quest: Saving Sharpbeak<br>**Horde:** [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | **Alliance:** [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run<br>**Horde:** [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Tuskblade Halberd](https://www.wowhead.com/forever/item=280059), about the same<br>Bonesnout the Unbroken, Blackmaw Hold, about 32% a run | [Thunderstrike](https://www.wowhead.com/forever/item=17223), about 0.5% less tank value<br>crafted | Righteous Orb x2 |
| Ranged/relic | [Idol of the Ursine Twins](https://www.wowhead.com/forever/item=279251), about 0.4% less tank value<br>crafted, Enchanting (raid materials: Hyjal Summit and The Barrow Deeps) | [Enraged Idol](https://www.wowhead.com/forever/item=272428), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |

*Currency: 125 Tarnished Undermine Reals.*

</details>

**Changed in the game since this page's data:**

- Blizzard's hotfix push 114930 (in the client's hotfix cache on 2026-12-10, after the simulator's data) changed **Enrage**: it now gives part of its rage at once and the rest over its duration. No simulator has it yet; this build casts Enrage about 4 times a fight, so its numbers here lack the earlier rage.

</details>

> **Notes on the lists**
>
> - Grovekeeper Leggings: its stats changed in the simulator's data after this page's (15 expertise became 15 Agility): re-chosen at the next update.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which. Tank sets are chosen on tank value (threat and damage taken) in the community simulator, with the lists' pools and rules, the set bonuses and each list taking the list below's set when that is better; not yet for tanks: no-PvP and faction sets, a check against published lists, the hit line and the effect race (the next pass).

</details>

## Consumables: raid ready (tanking)

<details>
<summary>What to bring as a tank, how much each adds, and the shopping list</summary>

> **The four core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains are tank value (threat and damage taken, weighted evenly), measured on 2026-12-12 in this page's True Pre-BiS tank set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +2.2% | 14 |
| Elixir of Greater Defense | +450 armor, 1 hour | +1.4% | 14 |
| Mighty Rage Potion | +60 Strength and rage, 20 sec, once a pull | +1.1% | 20 |
| Juju Power | +30 Strength, 30 min | +1.1% | 18 |

Each gain is the tank value you lose without the item, all the others on: threat and damage taken, weighted evenly. The gains do not add up.

Raced in the potion's place: Greater Stoneshield Potion, +4.8% tank value (much less damage taken, less threat). The page's set still drinks Mighty Rage Potion; bring Stoneshield for hard-hitting bosses. It takes the potion's place on those pulls, so the night's 20 potions can be any mix of the two.

<details>
<summary>Where they come from</summary>

- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Elixir of Greater Defense**: Alchemy.
- **Mighty Rage Potion**: Alchemy.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| R.O.I.D.S. | +25 Strength, 1 hour | +0.9% | 14 |
| Smoked Desert Dumplings | +20 Strength (Well Fed), 15 min | +0.7% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +0.6% | 34 |
| Gift of Arthas | +10 Shadow resistance, and a chance to weaken attackers (a proc), 30 min | +0.3% | 18 |

<details>
<summary>Where they come from</summary>

- **R.O.I.D.S.**: A Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages). It binds when picked up.
- **Smoked Desert Dumplings**: Cooked; the recipe is a quest reward in Silithus (Kitchen Assistance).
- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Gift of Arthas**: Alchemy.

</details>

### Health

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of the Titans | +1,200 health, 2 hours | health (not in tank value) | 2 |
| Rumsey Rum Black Label | +15 Stamina, 15 min | health (not in tank value) | 26 |
| Elixir of Lesser Fortitude | +120 health, 1 hour | health (not in tank value) | 14 |

Tank value counts threat and damage taken, not health, so these read no gain in the model. Health is what carries you through a spike the healers have not caught up with: keep them for the hard pulls.

<details>
<summary>Where they come from</summary>

- **Flask of the Titans**: Alchemy. The recipe drops from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix sells it.
- **Rumsey Rum Black Label**: Fished; the auction house.
- **Elixir of Lesser Fortitude**: Alchemy (trainer recipe).

</details>

### Shopping list for one raid night

- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Elixir of Greater Defense
- [ ] 20 × Mighty Rage Potion
- [ ] 18 × Juju Power (turn-in)
- [ ] 14 × R.O.I.D.S. (turn-in)
- [ ] 26 × Smoked Desert Dumplings
- [ ] 34 × Juju Might (turn-in)
- [ ] 18 × Gift of Arthas
- [ ] 2 × Flask of the Titans
- [ ] 26 × Rumsey Rum Black Label
- [ ] 14 × Elixir of Lesser Fortitude
- [ ] Greater Stoneshield Potion for hard-hitting bosses (shares the potion cooldown)

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Wild Thornroot | Gift of the Wild |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced for its spot on tank value (threat and damage taken) in the consumable pass of 2026-11-29/30. A change that gives up a survival stat for threat is a pair, and the page keeps the survival item.
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS tank set, the page setting (full raid, 180 s fights, in front of the boss), 12,000 fights on seeds 1 and 2, each item taken away in turn. Tank value weighs threat per second and damage taken per second evenly (the raid-tank profile).
- **Raced against the set, not in it:**
  - Elixir of Greater Fortitude for Elixir of Lesser Fortitude: +0.1% / +0.1% (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Lesser Fortitude: +0.2% / +0.2% (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Greater Defense: -1.3% / -1.3% (seeds 1 / 2)
  - Greater Stoneshield Potion for Mighty Rage Potion: +4.8% / +4.8% (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of the Titans, 1 Elixir of the Mongoose, 1 Elixir of Lesser Fortitude, 2 Gift of Arthas, 1 Elixir of Greater Defense, 4 Smoked Desert Dumplings, 2 Juju Power, 6 Juju Might, 1 R.O.I.D.S., 4 Rumsey Rum Black Label.
  - Per boss pull: 1 Mighty Rage Potion.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Elixir of Lesser Fortitude, Gift of Arthas, Elixir of Greater Defense, Smoked Desert Dumplings, Juju Power, Juju Might, R.O.I.D.S., Rumsey Rum Black Label.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Feral Combat — Shifting Power](../research/raid/builds/feral-combat-shifting-power-raid.md) (9/33/9, 1012 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/050022-55000032123012125001-054-12)
- [Feral Combat (optimized)](../research/raid/builds/opt-feral-cat-dps-raid-dps.md) (9/30/12, 863 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/050022-25000332023002125-0552-12)
- [Feral — Cat DPS](../research/raid/builds/feral-cat-dps.md) (9/32/10, 846 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/050022-55000332123002123-055-12)
- [Feral Combat — Raid tank](../research/raid/builds/feral-combat-bear-preset-tank.md) (9/32/10) — [open the talent tree](https://talentsforever.com/druid/60/050022-5023030212310112501-055-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

