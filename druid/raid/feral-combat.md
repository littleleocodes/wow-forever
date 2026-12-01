# Feral Combat Druid — Raid (group)

[Druid](../README.md) > [Raid (group)](README.md) > Feral Combat

**✅ Recommended** for raid (the best druid spec here, or within 3% of it).

**[Feral Combat — Raid](../research/raid/builds/feral-combat-open-raid.md)** (9/32/10) — [open the talent tree](https://talentsforever.com/druid/60/050022-52000332123012025001-055-12)

**Points with no effect on a boss:** **Furor** (2) and **Thick Hide** (3) are tier points for **Shredding Attacks**.

**Taken for raid utility:** **Feral Charge** (1) is not in the rotation: it is there for its interrupt, which the raid simulator does not measure.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds); it beat the hand-made build (Feral — Cat DPS), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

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

## Why this rotation

A raid cat opens from **Prowl** with **Ravage**, keeps **Rip** and **Rake** bleeding on the boss, turns mana into energy with **Shifting Power**, fills with **Shred** from behind and spends high energy on **Ferocious Bite**. This is the official simulator's own Feral rotation (again since 2026-11-20, when it beat ours by 0.8% on this build; the version of 2026-11-23 is one flat list where the earlier one picked a group by the number of targets and the points in **Blood Frenzy**, and on one boss it presses the same); the conditions it names (the lines marked "timing: see below") are explained here. In a 3-minute raid fight: **Shred** 47 casts, **Shifting Power** 22, **Rake** 19, **Rip** 14, **Ferocious Bite** 7; **Rip** 25% of the damage, **Shred** 24%, white swings 23%, **Rake** 16%.

**Why it works**

- The opener: **Prowl** before the pull and **Dash** to close in, then **Ravage** while still prowling, from behind: 435% weapon damage plus 98 and a combo point. The rotation drops **Prowl** instead when the approach is too long for the opener to land.
- **Rip** ("Rip due"): put it back up as soon as it falls off. With this build's 2 points in **Blood Frenzy** and **Shifting Power** that is at 5 combo points, or at 4 when one more **Shred** would not leave the energy for **Rip** on the next global cooldown, and not with under 8 seconds of the fight left. **Rend and Tear** adds 15% to your melee abilities on a bleeding target.
- **Rake** ("Rake due"): keep it on the boss unless it dies within 6 seconds: 76 damage plus 126 over 9 seconds and a combo point, and with **Rip** it keeps the boss bleeding for **Rend and Tear**.
- **Ferocious Bite**: **Predatory Discipline** makes it stop using up your extra energy while still hitting harder for it, so it is your high-energy dump. "Midfight Bite is worthwhile": 4 or more combo points, **Rip** with at least 3 seconds left, and the Bite's energy ("Bite energy is funded"): 75, or 60 at 5 points, or 45 with a Clearcasting proc. When the points and **Rip** are there but the energy is not, **Shred** holds and the energy builds ("Paid builder fits the energy pool"). "Fight-end Bite is worthwhile": at 5 points in the last 8 seconds, where a new **Rip** would not tick out; "Final-global Bite": in the very last second, with 2 or more points.
- **Shifting Power** ("Shifting Power ready"): 55% of your base mana for 40 energy, in **Cat Form** at 53 energy or less, so its 40 energy does not spill over your 100 cap; about 22 casts a fight, so mana is the cat's limit (see the caveats).
- **Shred** goes whenever a Clearcasting proc makes it free, ahead of **Rip** and **Rake** (only the Bites and **Shifting Power** come before it), and is otherwise the filler from behind ("Paid builder fits the energy pool": at 60 energy or more, or under 3 combo points): 1 combo point, 2 on a critical strike with **Blood Frenzy**.
- No powershifting any more: the list stays in **Cat Form**. Forever's **Furor** gives back the energy you left with instead of a flat 40, which does not pay for the global cooldowns of shifting out and back.

**Caveats**

- **Shred** and **Ravage** only work from behind. When the boss faces you, the rotation builds with **Claw** instead ("Claw can replace Shred").
- Mana: **Shifting Power** spends more than half your base mana, so the list leans on a raid's mana buffs, a mana potion and **Innervate** on yourself below 1,400 mana with the fight still going. Without Blessing of Wisdom or Mana Spring (a dungeon group, or alone) you run dry fast; solo, the fight lab found that drinking the mana back costs more time than the energy saves.
- The bear, under Tanking, plays the simulator's own tank list in **Dire Bear Form** on the simulator's own build: **Primal Bite** whenever it is ready; **Lacerate** on every other global cooldown, built to five stacks and refreshed before the five-stack bleed runs out; **Maul** queued with the rage left over, keeping enough for the next **Primal Bite**; **Faerie Fire** and **Demoralizing Roar** kept up when the raid does not supply them. **Lacerate** and **Primal Bite** carry most of the threat (39% and 20% of it in the simulator, **Maul** 30%): a bear without their talents can only queue **Maul**.
- The rotation casts **Ferocious Bite** at rank 5, the rank the simulator's spell data carries.

**When to change it**

- An add that dies within a few seconds: **Ferocious Bite** rather than **Rip**.
- If you pull the boss off the tank, **Cower** (20 energy, 10-second cooldown) lowers your threat by a large amount.
- If you cannot get behind the boss for the opener, skip **Prowl** and open with **Rake**.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Balance | 9 | Genesis 5, Nature's Majesty 2, Nature's Reach 2 |
| Feral Combat | 32 | Ferocity 5, Furor 2 (tier point: needed to reach Shredding Attacks), Shredding Attacks 3, Savage Fury 2, Sharpened Claws 2, Predatory Strikes 3, Predatory Discipline 1, Blood Frenzy 2, Natural Instinct 2, Rend and Tear 5, Shifting Power 1, Feral Charge 1, Thick Hide 3 (tier point: needed to reach Shredding Attacks) |
| Restoration | 10 | Heart of the Wild 5, Naturalist 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-01, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1039 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 934; True Pre-BiS 1039 (+11.2% over Easy Pre-BiS); True BiS 1039 (+11.2% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.1.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124) | quest: Lethtendris's Web, Dire Maul | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Finger | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP** | battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Bonecrusher](https://www.wowhead.com/forever/item=18420) | quest: The Treasure of the Shen'dralar | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397) | Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 5.8% of 8%.*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124) | quest: Lethtendris's Web, Dire Maul | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP** | battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Bonecrusher](https://www.wowhead.com/forever/item=18420) | quest: The Treasure of the Shen'dralar | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397) | Lord Roccor, Blackrock Depths, about 22% a run | - |

*Hit: melee (main hand) 5.8% of 8%.*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.9.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) | crafted, Enchanting | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) | crafted, Enchanting | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 1.0% less)* | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) | crafted, Enchanting | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.9.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Theramore Gloves](https://www.wowhead.com/forever/item=271948) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) | crafted, Enchanting | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Mokvar | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Mokvar | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Raider Gloves](https://www.wowhead.com/forever/item=272099) **PvP** | battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Mokvar | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: For The Horde! | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard, Exalted), sold by Grunnda Wolfheart | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) | crafted, Enchanting | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Feralheart Epaulets](https://www.wowhead.com/forever/item=226790) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Feralheart Bands](https://www.wowhead.com/forever/item=226788) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Agility (+9 Agility)](https://www.wowhead.com/forever/spell=1217203) (needs Essence of Air x2) |
| Hands | [Timbermaw Brawlers](https://www.wowhead.com/forever/item=19049) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Shifter's Belt](https://www.wowhead.com/forever/item=272396) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Warbear Woolies](https://www.wowhead.com/forever/item=15065) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Feralheart Walkers](https://www.wowhead.com/forever/item=226794) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Band of the Cultist](https://www.wowhead.com/forever/item=20721) | quest: Scepter of the Council or Abyssal Scepters, Silithus | - |
| Trinket | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde) | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Legionite Glaive](https://www.wowhead.com/forever/item=250619) *(you need Blacksmithing; otherwise [Bonecrusher](https://www.wowhead.com/forever/item=18420), about 1.0% less)* | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of the Dream](https://www.wowhead.com/forever/item=220606) | crafted, Enchanting | - |

*Hit: melee (main hand) 6% of 8%.*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc).*
*Currency: 175 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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); True Pre-BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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); True BiS: [full raid](https://wowsims.com/forever/druid/feralcat/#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).

**Consumables:** Flask: Flask of Distilled Wisdom (made by alchemists (recipe from Stratholme or Pix Xizzix); about 21 gold); Food: Flank au Poivre (crafted; about 17 silver); Potion: Mighty Rage Potion (made by alchemists; about 84 silver); Conjured: Thistle Tea (made by cooks; about 9 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)); Dragonbreath Chili; Main hand: Dense Weightstone (made by blacksmiths; about 6 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food. Not in Forever today: Elemental Sharpening Stone (-0.2% / -0.1%).

## Tanking

**[Feral Combat — Raid tank](../research/raid/builds/feral-combat-bear-preset-tank.md)** (9/32/10) — [open the talent tree](https://talentsforever.com/druid/60/050022-5023030212310112501-055-12)

Tank value 1.96: this build's threat and damage taken against the hand-written bear build (7/35/9) (= 1.00) in the same True Pre-BiS gear; this build: threat 3304 a second, damage taken 428 a second. A class's tank value compares builds of that class only. The reference is a weak bear build, so the 1.96 says this build is about twice as good as it, not as other classes' tanks.

**How this pick was checked:** a short check on 2026-11-22 (the simulator's build; every one-move and chain-move neighbour raced in a full raid, two rounds; it found +1.76% in 2 moves, above the 0.5% bar: a full search follows), under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.4.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) (needs Thick Leather x5, Silken Thread) |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) (needs Thick Leather x5, Silken Thread) |
| Waist | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963) | The Beast, Blackrock Spire, about 17% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) (needs Thick Leather x5, Silken Thread) |
| Finger | [Thrall's Resolve](https://www.wowhead.com/forever/item=12544) | quest: The Princess Saved? | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Honored), sold by Kelm Hargunth | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) | quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Tuskblade Halberd](https://www.wowhead.com/forever/item=280059) | Bonesnout the Unbroken, Blackmaw Hold, about 32% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198) | Magistrate Barthilas, Stratholme, about 13% a run | - |


#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.4.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP** | battleground (The League of Arathor (Alliance) or The Defilers (Horde), Exalted), The League of Arathor reputation | - |
| Back | [Cloak of Warding](https://www.wowhead.com/forever/item=18413) | crafted, Tailoring | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or sold by Kelm Hargunth (Horde) | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** | battleground (The League of Arathor (Alliance) or The Defilers (Horde), Honored), The League of Arathor reputation | - |
| Legs | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Feet | [Highlander's Leather Boots](https://www.wowhead.com/forever/item=20052) **PvP** | battleground (The League of Arathor (Alliance) or The Defilers (Horde), Revered), The League of Arathor reputation | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Finger | [Thrall's Resolve](https://www.wowhead.com/forever/item=12544) | quest: The Princess Saved? | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) | quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198) | Magistrate Barthilas, Stratholme, about 13% a run | - |

*Currency: 125 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.4. Here it also differs from True Pre-BiS outside the raid slots, in Legs (Grovekeeper Leggings): the True BiS make chose it with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Feralheart Cap](https://www.wowhead.com/forever/item=226792) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491) | quest: 1200 Tickets - Amulet of the Darkmoon | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Highlander's Leather Shoulders](https://www.wowhead.com/forever/item=20059) **PvP** | battleground (The League of Arathor (Alliance) or The Defilers (Horde), Exalted), The League of Arathor reputation | - |
| Back | [Cloak of Warding](https://www.wowhead.com/forever/item=18413) | crafted, Tailoring | [Enchant Cloak - Superior Defense](https://www.wowhead.com/forever/spell=20015) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or sold by Kelm Hargunth (Horde) | [Enchant Bracer - Superior Strength](https://www.wowhead.com/forever/spell=19984) |
| Hands | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063) | crafted, Leatherworking | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** | battleground (The League of Arathor (Alliance) or The Defilers (Horde), Honored), The League of Arathor reputation | - |
| Legs | [Grovekeeper Leggings](https://www.wowhead.com/forever/item=273896) | crafted, Leatherworking | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Feet | [Highlander's Leather Boots](https://www.wowhead.com/forever/item=20052) **PvP** | battleground (The League of Arathor (Alliance) or The Defilers (Horde), Revered), The League of Arathor reputation | [Forceful Rugged Armor Kit](https://www.wowhead.com/forever/item=252488) |
| Finger | [Thrall's Resolve](https://www.wowhead.com/forever/item=12544) | quest: The Princess Saved? | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) | quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198) | Magistrate Barthilas, Stratholme, about 13% a run | - |

*Currency: 125 Tarnished Undermine Reals.*

*Tank sets are chosen on tank value (threat and damage taken) in the community simulator, with the lists' pools and rules, the set bonuses and each list taking the list below's set when that is better; not yet for tanks: no-PvP and faction sets, a check against published lists, the hit line and the effect race (the next pass).*

**Consumables:** Flask: Flask of the Titans (made by alchemists (recipe from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix); about 20 gold); Food: Smoked Desert Dumplings (cooked; the recipe is a quest reward in Silithus (Kitchen Assistance); about 22 silver); Potion: Mighty Rage Potion (made by alchemists; about 84 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Elixir of Lesser Fortitude (made by alchemists (trainer recipe); about 10 silver), Gift of Arthas (made by alchemists; about 40 silver), Elixir of Greater Defense (made by alchemists; about 11 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), R.O.I.D.S. (a Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages)), Rumsey Rum Black Label (fished; the auction house; about 3 silver). (Prices: on one realm's Alliance auction house, November 2026.) Bear Bruscitti or Smoked Desert Dumplings (the same food); Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- Grovekeeper Leggings: its stats changed in the simulator's data after this page's (15 expertise became 15 Agility): re-chosen at the next update.

## Other builds of this spec

- [Feral Combat — Shifting Power](../research/raid/builds/feral-combat-shifting-power-raid.md) (9/33/9, 1020 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/050022-55000032123012125001-054-12)
- [Feral Combat (optimized)](../research/raid/builds/opt-feral-cat-dps-raid-dps.md) (9/30/12, 876 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/050022-25000332023002125-0552-12)
- [Feral — Cat DPS](../research/raid/builds/feral-cat-dps.md) (9/32/10, 859 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/050022-55000332123002123-055-12)
- [Feral Combat — Raid tank](../research/raid/builds/feral-combat-bear-preset-tank.md) (9/32/10) — [open the talent tree](https://talentsforever.com/druid/60/050022-5023030212310112501-055-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

