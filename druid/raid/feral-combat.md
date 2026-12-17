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

**How this pick was checked:** a full search on 2026-11-01 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1030 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 927 | - |
| True Pre-BiS | 1030 | +11.2% over Easy Pre-BiS |
| True BiS | 1030 | +11.2% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.2.

<details>
<summary>The Easy Pre-BiS set</summary>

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
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP** | battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Bolt's Charged Eyeball](https://www.wowhead.com/forever/item=280032) | Bolt, The Shaper's Terrace, about 52% a run | - |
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
| Legs | [Defias Enforcer's Legguards](https://www.wowhead.com/forever/item=276746), about 0.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>Blazeroar, Alcaz Prison, about 33% a run | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Albino Crocscale Boots](https://www.wowhead.com/forever/item=17728), about 1.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Rotgrip, Maraudon | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about 0.4% less<br>quest: The Princess's Surprise | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about 0.4% less<br>quest: The Princess's Surprise | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.4% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about 0.1% less<br>quest: Mapping the Way Forward | [Hammer of Thundering Hooves](https://www.wowhead.com/forever/item=280018), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 31% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198), about 0.6% less<br>Magistrate Barthilas, Stratholme, about 13% a run | [Idol of Shifting Tides](https://www.wowhead.com/forever/item=263411), about the same as the 2nd<br>quest: Aquatic Form | - |

*Hit: melee (main hand) 5.8% of 8%.*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.9.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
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
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | Essence of Fire |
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
| Ranged/relic | *without Enchanting:* [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Bolt's Charged Eyeball](https://www.wowhead.com/forever/item=280032) | Bolt, The Shaper's Terrace, about 52% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Blue Suede Hat](https://www.wowhead.com/forever/item=252482), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 0.9% less (loses the Feralheart Raiment 4-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.0% less<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 0.9% less (loses the Feralheart Raiment 4-piece bonus)<br>auction house | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd<br>quest: Deadliest Catch | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less<br>world drop: the auction house | [Traveler's Leggings](https://www.wowhead.com/forever/item=8300), about 0.8% less<br>auction house | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Sandstalker Ankleguards](https://www.wowhead.com/forever/item=12470), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>dungeon, Zerillis, Zul'Farrak | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.2% less<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Myrmidon's Signet](https://www.wowhead.com/forever/item=2246), about the same as the 2nd<br>auction house | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without Blacksmithing:* [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about the same as the 2nd<br>quest: Mapping the Way Forward | Righteous Orb x2 |
| Ranged/relic | *without Enchanting:* [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 7% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 61.9.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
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
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | Essence of Fire |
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
| Ranged/relic | *without Enchanting:* [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Bolt's Charged Eyeball](https://www.wowhead.com/forever/item=280032) | Bolt, The Shaper's Terrace, about 52% a run | - |
| Main hand | [Strataspike](https://www.wowhead.com/forever/item=278614) *(a raid reward)* | Amethrax, The Barrow Deeps, about 15% a kill | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) *(you need Enchanting)* | crafted, Enchanting | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 1.5% less (loses the Feralheart Raiment 4-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.2% less<br>Onyxia's Lair, quest: Celebrating Good Times | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.6% less<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about 0.9% less (loses the Feralheart Raiment 4-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.2% less<br>crafted, Leatherworking | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.0% less<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about 0.9% less (loses the Feralheart Raiment 4-piece bonus)<br>auction house | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>quest: Lethtendris's Web | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.8% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Panic Hands](https://www.wowhead.com/forever/item=260211), about the same as the 2nd<br>quest: Deadliest Catch | Essence of Earth x4 |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 0.4% less<br>crafted, Leatherworking | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 0.3% less<br>world drop: the auction house | [Grovekeeper Kilt](https://www.wowhead.com/forever/item=273888), about the same as the 2nd<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.7% less (loses the Feralheart Raiment 4-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Sandstalker Ankleguards](https://www.wowhead.com/forever/item=12470), about the same as the 2nd (loses the Feralheart Raiment 4-piece bonus)<br>dungeon, Zerillis, Zul'Farrak | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.2% less<br>quest: Blackmaw Reclamation | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | *without the raids:* [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.4% less<br>quest: Blackmaw Reclamation | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.5% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without the raids:* [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)*, about 0.2% less<br>crafted, Blacksmithing | [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 0.9% less<br>quest: The Treasure of the Shen'dralar | Righteous Orb x2 |
| Ranged/relic | *without Enchanting:* [Howling Idol](https://www.wowhead.com/forever/item=272427), about 0.8% less<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about 1.2% less<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 5% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*
*2 of the 5 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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)
- True BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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)

</details>

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one Thistle Tea each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 45% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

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
| Mighty Rage Potion | +60 Strength and rage, 20 sec, once a pull | +0.9% | 20 |
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.3% | 34 |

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

- **Flask of Distilled Wisdom**: Alchemy. The recipe drops from Grand Crusader Dathrohan in Stratholme, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.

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
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Kreeg's Stout Beatdown added: about 0 / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Distilled Wisdom, 1 Elixir of the Mongoose, 4 Flank au Poivre, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 Ground Scorpok Assay, 2 Dense Weightstone (main hand).
  - Per boss pull: 1 each of Mighty Rage Potion, Thistle Tea.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Flank au Poivre, Dragonbreath Chili, Juju Power, Juju Might, Ground Scorpok Assay.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A sharpening stone or weightstone is counted as kept through a death (the same item enchant as an oil; not checked in game).

</details>

</details>

## Tanking

<details>
<summary>The bear tank build, its tank value, how it was checked, and its three gear lists</summary>

**[Feral Combat — Raid tank](../research/raid/builds/feral-combat-bear-preset-tank.md)** (9/32/10) — [open the talent tree](https://talentsforever.com/druid/60/050022-5023030212310112501-055-12)

Tank value 1.98: this build's threat and damage taken against the hand-written bear build (7/35/9) (= 1.00) in the same True Pre-BiS gear; this build: threat 2623 a second, damage taken 478 a second. A class's tank value compares builds of that class only. The reference is a weak bear build, so the 1.98 says this build is about twice as good as it, not as other classes' tanks.

**How this pick was checked:** a short check on 2026-11-22 (the simulator's build; every one-move and chain-move neighbour raced in a full raid, two rounds; it found +1.76% in 2 moves, above the 0.5% bar: a full search follows) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

**This build in each list's set** (tank value against the page's reference build, the page setting, 10,000 fights on two seeds; True Pre-BiS is the page's tank value):

| List | Tank value | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 1.81 | - |
| True Pre-BiS | 1.98 | +9.4% over Easy Pre-BiS |
| True BiS | 2.12 | +17.6% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.0.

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
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP** | battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219) | quest: Blackmaw Reclamation | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275) | quest: Saving Sharpbeak | - |
| Main hand | [Tuskblade Halberd](https://www.wowhead.com/forever/item=280059) | Bonesnout the Unbroken, Blackmaw Hold, about 32% a run | [Enchant Weapon - Recovery](https://www.wowhead.com/forever/spell=1248761) |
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
| Wrist | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about the same<br>The Beast, Blackrock Spire, about 21% a run | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd<br>quest: Lethtendris's Web | - |
| Hands | [Panic Hands](https://www.wowhead.com/forever/item=260211), about 0.6% less tank value<br>quest: Deadliest Catch | [Gloves of the Pathfinder](https://www.wowhead.com/forever/item=21319), about the same as the 2nd<br>quest: Winterfall Activity | Thick Leather x5, Silken Thread |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.2% less tank value<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Highlander's Lizardhide Girdle](https://www.wowhead.com/forever/item=20046) **PvP**, about 1.2% less tank value<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Defias Enforcer's Legguards](https://www.wowhead.com/forever/item=276746), about 0.7% less tank value<br>Blazeroar, Alcaz Prison, about 33% a run | [Gryphon Rider's Leggings](https://www.wowhead.com/forever/item=9652), about 1.0% less tank value<br>quest: Saving Sharpbeak | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.8% less tank value<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about 1.1% less tank value<br>dungeon, Halycon, Blackrock Spire | Thick Leather x5, Silken Thread |
| Finger | [Ouroboros Ring](https://www.wowhead.com/forever/item=260216), about 0.3% less tank value<br>quest: Blackmaw Reclamation | [Ring of Protection](https://www.wowhead.com/forever/item=15855), about the same as the 2nd<br>quest: Hidden Treasures | - |
| Finger | [Ouroboros Ring](https://www.wowhead.com/forever/item=260216), about the same<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.1% less tank value<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 1.1% less tank value<br>quest: The Treasure of the Shen'dralar | [Beastslayer's Trident](https://www.wowhead.com/forever/item=279910), about the same as the 2nd<br>quest: Mapping the Way Forward | Pyrite x4, Silver Ore x4 |
| Ranged/relic | [Idol of Shifting Tides](https://www.wowhead.com/forever/item=263411), about 1.0% less tank value<br>quest: Aquatic Form | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about the same as the 2nd<br>Lord Roccor, Blackrock Depths, about 22% a run | - |

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.6.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cloak of Warding](https://www.wowhead.com/forever/item=18413) | crafted, Tailoring | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Feet | [Highlander's Leather Boots](https://www.wowhead.com/forever/item=20052) **PvP** | battleground (The League of Arathor, Revered), The League of Arathor reputation | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP** | battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275) | quest: Saving Sharpbeak | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198) | Magistrate Barthilas, Stratholme, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.2% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.1% less tank value<br>quest: In Dreams | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.4% less tank value<br>dungeon, Immol'thar, Dire Maul | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.1% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Lizardhide Shoulders](https://www.wowhead.com/forever/item=20060) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Stoneskin Gargoyle Cape](https://www.wowhead.com/forever/item=13397), about the same as the 2nd<br>Stonespine, Stratholme, about 34% a run | - |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.7% less tank value<br>crafted, Leatherworking | [Feralheart Armor](https://www.wowhead.com/forever/item=226804), about 1.1% less tank value<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.4% less tank value<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd<br>quest: Lethtendris's Web | - |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP**, about 1.5% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.7% less tank value<br>crafted, Leatherworking | Essence of Earth x4 |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.5% less tank value<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Shifter's Belt](https://www.wowhead.com/forever/item=272396), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 1.2% less tank value<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about the same as the 2nd<br>The Beast, Blackrock Spire, about 17% a run | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.8% less tank value<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about the same as the 2nd<br>Rattlegore, Scholomance, about 17% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 0.2% less tank value<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.1% less tank value<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Tuskblade Halberd](https://www.wowhead.com/forever/item=280059), about the same<br>Bonesnout the Unbroken, Blackmaw Hold, about 32% a run | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)*, about 1.1% less tank value<br>crafted, Blacksmithing | Righteous Orb x2 |
| Ranged/relic | [Enraged Idol](https://www.wowhead.com/forever/item=272428), about 0.6% less tank value<br>Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397), about the same as the 2nd<br>Lord Roccor, Blackrock Depths, about 22% a run<br>*May be the best:* [Idol of Rejuvenation](https://www.wowhead.com/forever/item=22398), about 0.7% less tank value on its stats alone (its effect is not simulated) | - |

*Currency: 125 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 64.4. Here it differs from True Pre-BiS outside the raid slots, in Hands (Theramore Gloves), Ranged/relic (Idol of the Moon): the True BiS make chose them with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Roostkeeper's Visage](https://www.wowhead.com/forever/item=278273) *(a raid reward)* | Sylvestris Dusksong, Hyjal Summit, seen in 1 of 36 kills | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Eskhandar's Collar](https://www.wowhead.com/forever/item=18205) *(a raid reward)* | Onyxia, Onyxia's Lair, about 10% a kill | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Eskhandar's Pelt](https://www.wowhead.com/forever/item=18204) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 5.5% a kill | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Wrist | [Astral Bindings](https://www.wowhead.com/forever/item=278300) *(a raid reward)* | Anara Chillwind, Hyjal Summit, seen in 4 of 23 kills | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Winterhide Cinch](https://www.wowhead.com/forever/item=278616) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 13% a kill | - |
| Legs | [Greatbear Legguards](https://www.wowhead.com/forever/item=278958) *(a raid reward)* | Elder Tangleclaw, The Barrow Deeps, about 10% a kill | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Feet | [Ashleaf Treads](https://www.wowhead.com/forever/item=278409) *(a raid reward)* | Mave Whisperwind, Hyjal Summit, seen in 1 of 5 kills | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Finger | [Ring of Violet Diamonds](https://www.wowhead.com/forever/item=278921) *(a raid reward)* | Amethrax, The Barrow Deeps, about 6.6% a kill | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Prism of Duality](https://www.wowhead.com/forever/item=278304) *(effect not simulated)* *(a raid reward)* | Anara Chillwind, Hyjal Summit, seen in 5 of 23 kills | - |
| Main hand | [Abysswalker Greathammer](https://www.wowhead.com/forever/item=280206) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Idol of the Moon](https://www.wowhead.com/forever/item=23197) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.2% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Feralheart Faceguard](https://www.wowhead.com/forever/item=226801), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Neck | *without the raids:* [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.1% less tank value<br>quest: In Dreams | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 1.1% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Highlander's Lizardhide Shoulders](https://www.wowhead.com/forever/item=20060) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | *without the raids:* [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about the same<br>Baron Rivendare, Stratholme, about 14% a run | [Stoneskin Gargoyle Cape](https://www.wowhead.com/forever/item=13397), about the same as the 2nd<br>Stonespine, Stratholme, about 34% a run | - |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 0.7% less tank value<br>crafted, Leatherworking | [Feralheart Armor](https://www.wowhead.com/forever/item=226804), about 1.1% less tank value<br>Tier 0.5 chain, sold by Deliana | - |
| Wrist | *without the raids:* [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 0.4% less tank value<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about the same as the 2nd<br>quest: Lethtendris's Web | - |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049), about 1.7% less tank value<br>crafted, Leatherworking | [Feralheart Grips](https://www.wowhead.com/forever/item=226802), about 2.0% less tank value<br>Tier 0.5 chain, sold by Deliana | Essence of Earth x4 |
| Waist | *without the raids:* [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.5% less tank value<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Shifter's Belt](https://www.wowhead.com/forever/item=272396), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | *without the raids:* [Grovekeeper Leggings](https://www.wowhead.com/forever/item=273896), about the same<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Grovekeeper Kilt](https://www.wowhead.com/forever/item=273888), about 0.8% less tank value<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Feet | *without the raids:* [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 0.8% less tank value<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Boots of Ferocity](https://www.wowhead.com/forever/item=22472), about the same as the 2nd<br>Tier 0.5 chain, Isalien, Dire Maul | - |
| Finger | *without the raids:* [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.1% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about 1.1% less tank value<br>quest: Blackmaw Reclamation | [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 1.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Trinket | *without the raids:* [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275), about the same<br>quest: Saving Sharpbeak | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.3% less tank value<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without the raids:* [Tuskblade Halberd](https://www.wowhead.com/forever/item=280059), about the same<br>Bonesnout the Unbroken, Blackmaw Hold, about 32% a run | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing)*, about 1.1% less tank value<br>crafted, Blacksmithing | Righteous Orb x2 |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198), about the same<br>Magistrate Barthilas, Stratholme, about 13% a run | [Idol of the Ursine Twins](https://www.wowhead.com/forever/item=279251), about 0.4% less tank value<br>crafted, Enchanting (raid materials: Hyjal Summit and The Barrow Deeps)<br>*May be the best:* [Idol of Rejuvenation](https://www.wowhead.com/forever/item=22398), about 0.7% less tank value on its stats alone (its effect is not simulated) | - |

*Currency: 125 Tarnished Undermine Reals.*
*Effects not simulated (the item counts for its stats only): Prism of Duality. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which. Tank sets are chosen on tank value (threat and damage taken) in the community simulator, with the lists' pools and rules, the set bonuses and each list taking the list below's set when that is better; not yet for tanks: no-PvP and faction sets, a check against published lists, the hit line and the effect race (the next pass).*

</details>

</details>

> **Notes on the lists**
>
> - True BiS: Against the earlier True BiS set, this one holds about 1% more threat (2,815 against 2,788 a second) and takes about 3% more damage (443 against 430 a second).

</details>

## Consumables: raid ready (tanking)

<details>
<summary>What to bring as a tank, how much each adds, and the shopping list</summary>

> **The four core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains are tank value (threat and damage taken, weighted evenly), measured on 2026-12-17 in this page's True Pre-BiS tank set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +2.3% | 14 |
| Elixir of Greater Defense | +450 armor, 1 hour | +1.5% | 14 |
| Mighty Rage Potion | +60 Strength and rage, 20 sec, once a pull | +1.3% | 20 |
| Juju Power | +30 Strength, 30 min | +1.1% | 18 |

Each gain is the tank value you lose without the item, all the others on: threat and damage taken, weighted evenly. The gains do not add up.

Raced in the potion's place: Greater Stoneshield Potion, +5.1% tank value (much less damage taken, less threat). The page's set still drinks Mighty Rage Potion; bring Stoneshield for hard-hitting bosses. It takes the potion's place on those pulls, so the night's 20 potions can be any mix of the two.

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
| Gift of Arthas | +10 Shadow resistance, and a chance to weaken attackers (a proc), 30 min | +0.3% | 14 |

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

- **Flask of the Titans**: Alchemy. The recipe drops from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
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
- [ ] 14 × Gift of Arthas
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
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS tank set, the page setting (full raid, 180 s fights, in front of the boss), 12,000 fights on seeds 1 and 2, each item taken away in turn. Tank value weighs threat per second and damage taken per second evenly (the raid-tank profile).
- **Raced against the set, not in it:**
  - Elixir of Greater Fortitude for Elixir of Lesser Fortitude: about 0 / about 0 (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Lesser Fortitude: +0.2% / +0.2% (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Greater Defense: -1.4% / -1.4% (seeds 1 / 2)
  - Greater Stoneshield Potion for Mighty Rage Potion: +5.2% / +5.1% (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of the Titans, 1 Elixir of the Mongoose, 1 Elixir of Lesser Fortitude, 1 Gift of Arthas, 1 Elixir of Greater Defense, 4 Smoked Desert Dumplings, 2 Juju Power, 6 Juju Might, 1 R.O.I.D.S., 4 Rumsey Rum Black Label.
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
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

