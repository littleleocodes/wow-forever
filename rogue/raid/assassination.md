# Assassination Rogue — Raid (group)

[Rogue](../README.md) > [Raid (group)](README.md) > Assassination

**[Assassination — Raid](../research/raid/builds/assassination-open-raid.md)** (31/19/1) — [open the talent tree](https://talentsforever.com/rogue/60/00530320250151031-30331300020103-001-12)

**Points with no effect on a boss:** **Deflection** (1) is a tier point for **Flawless Execution**; **Lightning Reflexes** (3) is a tier point for **Puncturing Wounds**.

> 🔬 Derived build: found by this project's open talent search (every legal build, no tree rule, in the community's raid simulator in a full raid, raced against the rotation's builds). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Keep up all fight:** **Slice and Dice**.

**Then press the first one that is ready**, top to bottom:

1. **Garrote**: keep it on the target (timing: see below)
2. **Vanish** when Garrote is not on the target (timing: see below); no global cooldown, so press it alongside the others
3. **Shank** (timing: see below)
4. **Eviscerate** (timing: see below)
5. **Mutilate** (timing: see below)

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Assassination in a raid is a Mutilate rotation: **Mutilate** builds combo points two at a time, **Slice and Dice** stays up, and every 3 or more points go into **Eviscerate**. **Shank** goes on cooldown to keep **Venom** going, and **Vanish** opens one **Garrote** early in the fight.

**Why it works**

- **Slice and Dice** is 30% more attack speed: more white hits (22% of your damage in a full raid, 28% with Windfury Totem's extra swings) and more chances for your poisons, which can proc on every weapon strike. Put it back up the moment it drops, even with 1 combo point; the list never refreshes it early.
- **Eviscerate** goes at 3 or more points: **Mutilate** brings 2 at once, **Seal Fate** adds a third when it crits (**Puncturing Wounds** gives **Mutilate** 15% more crit chance), and **Ruthlessness** adds a point after 60% of your finishers, so waiting for 5 wastes points. The rotation search measured 3 or more 0.6% better than 5.
- Each **Eviscerate** pays for itself: **Flawless Execution** cuts its cost from 35 to 20 energy, and **Relentless Strikes** gives each combo point a 20% chance to restore 25 energy. In the removal runs of 2026-11-10 (before client 1.60.1.71309) these were the build's two most valuable talents (removing **Relentless Strikes** cost 12% of its damage, **Flawless Execution** 9%). **Coup de Grace** and **Aggression** add 20% and 30% to **Eviscerate**, about a quarter of your damage.
- **Mutilate** is your builder and filler: 60 energy, both weapons for 100% weapon damage plus 88 each, 2 combo points, 50% more damage against a poisoned target; about 43 a fight and 23% of your damage. Its tooltip, unlike **Backstab**'s, does not ask you to stand behind the target. **Malice** and **Lethality** make its crits more frequent and bigger, and every crit feeds **Seal Fate**.
- **Shank** goes on its 10-second cooldown at 80 energy or less: it costs 5 energy, gives back 25, and with **Venom** raises your poison damage by 30% and your chance to apply poisons by 20% for 6 seconds (removing **Venom** cost 7% in the runs of 2026-11-10). Poisons are 18% of your damage in a full raid: **Instant Poison** on the main hand, **Deadly Poison** on the off hand, with **Vile Poisons** adding 20% to their damage and **Improved Poisons** 2% to their chance to land.

**Caveats**

- **Garrote** is on the list, but it only works from stealth: the simulator presses **Vanish** a second into the fight and opens a **Garrote** right after, once a fight (**Vanish** has a 5-minute cooldown; that **Garrote** is under 1% of your damage). Starting the fight in **Stealth** was not simulated.
- There is no **Expose Armor** in the list: in a full raid a warrior keeps Sunder Armor on the boss, and the two do not stack (only the stronger one counts).
- The list ends with **Backstab**, but this build never casts it: **Mutilate** is the builder whenever you have under 5 points. Blizzard built Forever's Assassination around **Mutilate** and **Venom**, and the simulator agrees: our hand-made Seal Fate **Backstab** build (assassination-seal-fate-raid, 28/21/2, under Other builds in the research pages) is far behind it in a full raid (15% on the earlier simulator version; not raced again).
- Poisons now go on a weapon together with a sharpening stone (Blizzard's rogue deep dive, 2026-10-07), so use both.

**When to change it**

- In the last 6 seconds, start no **Slice and Dice**: keep putting 3 or more points into **Eviscerate** even with it down.
- If no warrior keeps Sunder Armor on the target (a small group or a dungeon), keep **Expose Armor** up. The simulator's list has a switch for it, off in a raid: at 5 points, renew it when it has 16 seconds or less left, before any other finisher. An earlier search on the training dummy, where nothing else lowers armor, measured about 9% from it.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Assassination | 31 | Malice 5, Ruthlessness 3, Improved Slice and Dice 3, Vigor 2, Lethality 2, Vile Poisons 5, Improved Poisons 1, Relentless Strikes 5, Venom 1, Seal Fate 3, Mutilate 1 |
| Combat | 19 | Coup de Grace 3, Lightning Reflexes 3 (tier point: needed to reach Puncturing Wounds), Puncturing Wounds 3, Deflection 1 (tier point: needed to reach Flawless Execution), Precision 3, Composure 2, Flawless Execution 1, Aggression 3 |
| Subtlety | 1 | Opportunity 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-10 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-14): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 1068 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 942 | - |
| True Pre-BiS | 1068 | +13.3% over Easy Pre-BiS |
| True BiS | 1073 | +13.9% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.3.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404) | The Unforgiven, Stratholme, about 19% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | - |
| Shoulders | [Shadowcraft Spaulders](https://www.wowhead.com/forever/item=16708) | Cannon Master Willey, Stratholme, about 16% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Shadowcraft Tunic](https://www.wowhead.com/forever/item=16721) | General Drakkisath, Blackrock Spire, about 9.9% a run | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375) | Prince Tortheldrin, Dire Maul, about 21% a run | [Enchant Bracer - Lesser Agility](https://www.wowhead.com/forever/spell=1248460) |
| Hands | [Shadowcraft Gloves](https://www.wowhead.com/forever/item=16712) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 17% a run | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Shadowcraft Pants](https://www.wowhead.com/forever/item=16709) | Baron Rivendare, Stratholme, about 9.2% a run | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711) | Rattlegore, Scholomance, about 17% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Pip's Skinner](https://www.wowhead.com/forever/item=12709) | The Beast, Blackrock Spire, about 20% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Tooth of the Matriarch](https://www.wowhead.com/forever/item=280021) | Direhorn Matriarch, The Shaper's Terrace, about 34% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 0.3% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Ebon Mask](https://www.wowhead.com/forever/item=19984), about 0.7% less<br>quest: The Azure Key | - |
| Neck | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about 0.3% less<br>quest: Falrin's Vendetta | [Imperial Jewel](https://www.wowhead.com/forever/item=11933), about 0.7% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 2.3% less (loses the Shadowcraft Armor 5-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Dark Warder's Pauldrons](https://www.wowhead.com/forever/item=22241), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>Warder Stilgiss, Blackrock Depths, about 27% a run | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.4% less<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about 2.8% less (loses the Shadowcraft Armor 5-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | [Nightbrace Tunic](https://www.wowhead.com/forever/item=12603), about 3.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Solakar Flamewreath, Blackrock Spire | - |
| Wrist | [Warpwood Bracers](https://www.wowhead.com/forever/item=270124), about 0.4% less<br>quest: Lethtendris's Web | [Wristguards of Renown](https://www.wowhead.com/forever/item=22204), about the same as the 2nd<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Hands | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about 2.4% less (loses the Shadowcraft Armor 5-piece bonus)<br>quest: Unfinished Gordok Business | [Gargoyle Slashers](https://www.wowhead.com/forever/item=13957), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Kirtonos the Herald, Scholomance | - |
| Waist | [Mugger's Belt](https://www.wowhead.com/forever/item=18505), about 0.3% less<br>dungeon, Captain Kromcrush, Dire Maul | [Cloudrunner Girdle](https://www.wowhead.com/forever/item=13252), about 0.6% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Legs | [Blademaster Leggings](https://www.wowhead.com/forever/item=12963), about 1.9% less (loses the Shadowcraft Armor 5-piece bonus)<br>The Beast, Blackrock Spire, about 17% a run | [Defias Enforcer's Legguards](https://www.wowhead.com/forever/item=276746), about 2.2% less (loses the Shadowcraft Armor 5-piece bonus)<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Feet | [Swiftwalker Boots](https://www.wowhead.com/forever/item=12553), about 2.7% less (loses the Shadowcraft Armor 5-piece bonus)<br>Princess Moira Bronzebeard, Blackrock Depths, about 20% a run | [Pads of the Dread Wolf](https://www.wowhead.com/forever/item=13210), about the same as the 2nd (loses the Shadowcraft Armor 5-piece bonus)<br>dungeon, Halycon, Blackrock Spire | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about 0.1% less<br>quest: The Princess's Surprise | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Magni's Will](https://www.wowhead.com/forever/item=12548), about 0.2% less<br>quest: The Princess's Surprise | [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about the same as the 2nd<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.4% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Darrowspike](https://www.wowhead.com/forever/item=13984), about 0.4% less<br>quest: The Lich, Ras Frostwhisper | [Bonescraper](https://www.wowhead.com/forever/item=13368), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 8.6% a run | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Bonescraper](https://www.wowhead.com/forever/item=13368), about 0.2% less<br>Baron Rivendare, Stratholme, about 8.6% a run | [Darrowspike](https://www.wowhead.com/forever/item=13984), about the same as the 2nd<br>quest: The Lich, Ras Frostwhisper | Essence of Air x2; Timbermaw Hold, Honored |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about 0.2% less<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 9.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Shadowcraft Armor (2pc), Shadowcraft Armor (3pc), Shadowcraft Armor (5pc).*
*Set bonus not simulated: Shadowcraft Armor (4 pieces): an effect the simulator does not play*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.2.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 3.4% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826), about 3.8% less (loses the Stormshroud Armor 3-piece bonus)<br>Tier 0.5 chain, sold by Deliana | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 2.1% less (loses the Darkmantle Armor 4-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 4.4% less (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>Tier 0.5 chain, sold by Deliana | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 4.1% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>world drop: the auction house | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about 3.1% less (loses the Darkmantle Armor 4-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.0% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.8% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 1.9% less<br>auction house | [Electrified Dagger](https://www.wowhead.com/forever/item=19100) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Revered), sold by Gaelden Hammersmith | Righteous Orb x2 |
| Off hand | [Shadowblade](https://www.wowhead.com/forever/item=2163), about 0.2% less<br>auction house | [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about 0.2% less<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 11.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Stormshroud Armor (2pc), Stormshroud Armor (3pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-12-12 with the simulator of that date): Off hand: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843) in place of [Distracting Dagger](https://www.wowhead.com/forever/item=18392); Ranged/relic: [Premier Grand Marshal's Bullseye](https://www.wowhead.com/forever/item=272841) in place of [Satyr's Bow](https://www.wowhead.com/forever/item=18323).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Darkmantle Cap](https://www.wowhead.com/forever/item=226829) | Tier 0.5 chain, sold by Deliana | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Darkmantle Tunic](https://www.wowhead.com/forever/item=226825) | Tier 0.5 chain, sold by Deliana | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Darkmantle Bracers](https://www.wowhead.com/forever/item=226830) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Darkmantle Footpads](https://www.wowhead.com/forever/item=226831) | Tier 0.5 chain, sold by Deliana | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Distracting Dagger](https://www.wowhead.com/forever/item=18392) | Prince Tortheldrin, Dire Maul, about 18% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Satyr's Bow](https://www.wowhead.com/forever/item=18323) | Zevrim Thornhoof, Dire Maul, about 18% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.6% less (loses the Darkmantle Armor 4-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Beads of Ogre Might](https://www.wowhead.com/forever/item=22150), about the same as the 2nd<br>quest: Falrin's Vendetta | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 4.2% less (loses the Stormshroud Armor 3-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Windserpent Scaled Cloak](https://www.wowhead.com/forever/item=284866), about the same as the 2nd<br>world drop, Arash-ethis, Feralas | Essence of Fire |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 1.9% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>crafted, Leatherworking | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.3% less (loses the Darkmantle Armor 4-piece bonus)<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about the same as the 2nd (loses the Darkmantle Armor 4-piece bonus)<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 4.4% less (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063), about 5.0% less (loses the Stormshroud Armor 3-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 4.2% less (loses the Stormshroud Armor 3-piece bonus)<br>world drop: the auction house | [Devilsaur Leggings](https://www.wowhead.com/forever/item=15062), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>crafted, Leatherworking | - |
| Feet | [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.8% less (loses the Darkmantle Armor 4-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about 3.1% less (loses the Darkmantle Armor 4-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.2% less<br>Princess Theradras, Maraudon, about 45% a run | [Painweaver Band](https://www.wowhead.com/forever/item=13098), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.0% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 0.8% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 1.9% less<br>auction house | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about the same as the 2nd<br>Plugger Spazzring, Blackrock Depths, about 26% a run | Righteous Orb x2 |
| Off hand | [Shadowblade](https://www.wowhead.com/forever/item=2163), about 0.2% less<br>auction house | [Heartseeker](https://www.wowhead.com/forever/item=12783), about the same as the 2nd<br>crafted, Blacksmithing | Righteous Orb x2 |
| Ranged/relic | [Precisely Calibrated Boomstick](https://www.wowhead.com/forever/item=2100), about 0.2% less<br>world drop: the auction house | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about the same as the 2nd<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 11.2% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Darkmantle Armor (2pc), Stormshroud Armor (2pc), Stormshroud Armor (3pc), Darkmantle Armor (4pc).*
*Set bonus not simulated: Darkmantle Armor (3 pieces): Restores 15 health per 5 sec.*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 62.6. Here it differs from True Pre-BiS outside the raid slots, in Chest (Dawn Armor), Wrist (Forest Stalker's Bracers), Off hand (Heartseeker): the raid items (Head, Neck, Back, Feet, Finger, Ranged/relic) break True Pre-BiS's Darkmantle Armor (2pc), Darkmantle Armor (4pc), so the set is chosen again around them.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Grimstitch Mask](https://www.wowhead.com/forever/item=280877) *(a raid reward)* | Corrupted Helm of the Sentinel from Onyxia (Onyxia's Lair; 60%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Seed of Unreason](https://www.wowhead.com/forever/item=278271) *(a raid reward)* | Ancient of Decay, Hyjal Summit, about 10% a kill | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Phantom Commander Cloak](https://www.wowhead.com/forever/item=278259) *(a raid reward)* | Vaelorian, Hyjal Summit, about 2.9% a kill | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) *(True Pre-BiS's Darkmantle Tunic wins only with the Darkmantle Armor 4-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP** *(True Pre-BiS's Darkmantle Bracers wins only with the Darkmantle Armor 4-piece bonus; True BiS doesn't keep it)* | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=280878) *(a raid reward)* | Corrupted Boots of the Sentinel from Tracker Stillwind (Hyjal Summit; seen in 3 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Heartseeker](https://www.wowhead.com/forever/item=12783) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Crystalstring Hornbow](https://www.wowhead.com/forever/item=278666) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 14% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.2% less (loses the Grimstitch Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.6% less (loses the Grimstitch Armor 2-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.5% less<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about 3.4% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Darkmantle Spaulders](https://www.wowhead.com/forever/item=226826), about 3.8% less (loses the Stormshroud Armor 3-piece bonus)<br>Tier 0.5 chain, sold by Deliana | - |
| Back | *without the raids:* [Cloak of the Honor Guard](https://www.wowhead.com/forever/item=20073) **PvP**, about 0.2% less<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 2.3% less<br>crafted, Leatherworking | [Stormshroud Armor](https://www.wowhead.com/forever/item=15056), about 3.3% less<br>crafted, Leatherworking | - |
| Wrist | [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.3% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about the same as the 2nd<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 4.4% less (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Darkmantle Grips](https://www.wowhead.com/forever/item=226828), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>Tier 0.5 chain, sold by Deliana | - |
| Waist | [Highlander's Leather Girdle](https://www.wowhead.com/forever/item=20045) **PvP**, about 0.8% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about the same as the 2nd<br>crafted, Leatherworking | - |
| Legs | [Sentinel's Leather Pants](https://www.wowhead.com/forever/item=22749) **PvP**, about 4.1% less (loses the Stormshroud Armor 3-piece bonus)<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>world drop: the auction house | - |
| Feet | *without the raids:* [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.8% less (loses the Grimstitch Armor 2-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about 3.1% less (loses the Grimstitch Armor 2-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | *without the raids:* [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.0% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 1.9% less<br>auction house | [Electrified Dagger](https://www.wowhead.com/forever/item=19100) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Revered), sold by Gaelden Hammersmith | Righteous Orb x2 |
| Off hand | [Shadowblade](https://www.wowhead.com/forever/item=2163), about 0.2% less<br>auction house | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Righteous Orb x2 |
| Ranged/relic | *without the raids:* [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about 0.1% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 12.8% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Stormshroud Armor (2pc), Stormshroud Armor (3pc), Grimstitch Armor (2pc).*
*Currency: 100 Tarnished Undermine Reals.*

</details>

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.0% DPS on the same fights, measured on 2026-12-13 with the simulator of that date): Off hand: [Premier Grand Marshal's Dirk](https://www.wowhead.com/forever/item=272843) in place of [Heartseeker](https://www.wowhead.com/forever/item=12783).

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Chest (Dawn Armor), Off hand (Heartseeker): the raid items (Head, Neck, Back, Wrist, Feet, Finger, Finger, Ranged/relic) break True Pre-BiS's Darkmantle Armor (2pc), Darkmantle Armor (4pc), so the set is chosen again around them.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Grimstitch Mask](https://www.wowhead.com/forever/item=280877) *(a raid reward)* | Corrupted Helm of the Sentinel from Onyxia (Onyxia's Lair; 60%), turned in to Loren Ravenlock, Hyjal, with the Eye of Blackhand and the Eye of Drakkisath (Upper Blackrock Spire) | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Neck | [Seed of Unreason](https://www.wowhead.com/forever/item=278271) *(a raid reward)* | Ancient of Decay, Hyjal Summit, about 10% a kill | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Stormshroud Shoulders](https://www.wowhead.com/forever/item=15058) | crafted, Leatherworking | - |
| Back | [Phantom Commander Cloak](https://www.wowhead.com/forever/item=278259) *(a raid reward)* | Vaelorian, Hyjal Summit, about 2.9% a kill | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Dawn Armor](https://www.wowhead.com/forever/item=252483) *(True Pre-BiS's Darkmantle Tunic wins only with the Darkmantle Armor 4-piece bonus; True BiS doesn't keep it)* | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of the Abyss](https://www.wowhead.com/forever/item=278435) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 9 of 48 kills | [Enchant Bracer - Superior Agility](https://www.wowhead.com/forever/spell=1248599) |
| Hands | [Stormshroud Gloves](https://www.wowhead.com/forever/item=21278) | crafted, Leatherworking | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Assassin's Waistguard](https://www.wowhead.com/forever/item=272395) | Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Stormshroud Pants](https://www.wowhead.com/forever/item=15057) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Agility)](https://www.wowhead.com/forever/item=11647) |
| Feet | [Grimstitch Boots](https://www.wowhead.com/forever/item=280878) *(a raid reward)* | Corrupted Boots of the Sentinel from Tracker Stillwind (Hyjal Summit; seen in 3 of 7 kills), turned in to Loren Ravenlock, Hyjal, with an Everfrost Sample and Gandling's Signet Ring (Scholomance) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Loop of Lingering Echoes](https://www.wowhead.com/forever/item=278433) *(a raid reward)* | Gharalis the Abyssal, Hyjal Summit, seen in 6 of 48 kills | - |
| Finger | [Gloomrunner's Ring](https://www.wowhead.com/forever/item=278426) *(a raid reward)* | Old Gloomlurker, Hyjal Summit, about 10% a kill | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Felstriker](https://www.wowhead.com/forever/item=12590) | Warchief Rend Blackhand, Blackrock Spire, about 1.2% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [Heartseeker](https://www.wowhead.com/forever/item=12783) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Crystalstring Hornbow](https://www.wowhead.com/forever/item=278666) *(a raid reward)* | Chillhowl, The Barrow Deeps, about 14% a kill | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | *without the raids:* [Outlaw's Collar](https://www.wowhead.com/forever/item=279253), about 2.2% less (loses the Grimstitch Armor 2-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 2.6% less (loses the Grimstitch Armor 2-piece bonus)<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | *without the raids:* [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same<br>Onyxia's Lair, quest: Celebrating Good Times | [Mark of Fordring](https://www.wowhead.com/forever/item=15411), about 0.5% less<br>quest: In Dreams | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927), about 4.2% less (loses the Stormshroud Armor 3-piece bonus)<br>Pyroguard Emberseer, Blackrock Spire, about 19% a run | [Wyrmtongue Shoulders](https://www.wowhead.com/forever/item=13358), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Balnazzar, Stratholme | - |
| Back | *without the raids:* [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.2% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Shifting Cloak](https://www.wowhead.com/forever/item=18511), about 0.5% less<br>crafted, Leatherworking | Essence of Fire |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484), about 2.3% less<br>crafted, Leatherworking | [Stormshroud Armor](https://www.wowhead.com/forever/item=15056), about 3.3% less<br>crafted, Leatherworking | - |
| Wrist | *without the raids:* [Bracers of the Eclipse](https://www.wowhead.com/forever/item=18375), about 2.3% less<br>Prince Tortheldrin, Dire Maul, about 21% a run | [Deepfury Bracers](https://www.wowhead.com/forever/item=13120), about the same as the 2nd<br>auction house | - |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 4.4% less (loses the Stormshroud Armor 3-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Devilsaur Gauntlets](https://www.wowhead.com/forever/item=15063), about 5.0% less (loses the Stormshroud Armor 3-piece bonus)<br>crafted, Leatherworking | - |
| Waist | [Might of the Timbermaw](https://www.wowhead.com/forever/item=19044), about 1.0% less<br>crafted, Leatherworking | [Belt of the Trickster](https://www.wowhead.com/forever/item=22325), about the same as the 2nd<br>Tier 0.5 chain, Mor Grayhoof, Blackrock Spire | - |
| Legs | [Plaguehound Leggings](https://www.wowhead.com/forever/item=18736), about 4.2% less (loses the Stormshroud Armor 3-piece bonus)<br>world drop: the auction house | [Grimstitch Pants](https://www.wowhead.com/forever/item=273928), about the same as the 2nd (loses the Stormshroud Armor 3-piece bonus)<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Feet | *without the raids:* [Shadowcraft Boots](https://www.wowhead.com/forever/item=16711), about 2.8% less (loses the Grimstitch Armor 2-piece bonus)<br>Rattlegore, Scholomance, about 17% a run | [Apprentice's Protective Treads](https://www.wowhead.com/forever/item=280078), about 3.1% less (loses the Grimstitch Armor 2-piece bonus)<br>Gortek the Apprentice, Blackmaw Hold, about 40% a run | - |
| Finger | *without the raids:* [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about 0.6% less<br>Princess Theradras, Maraudon, about 45% a run | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | *without the raids:* [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.3% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Blackstone Ring](https://www.wowhead.com/forever/item=17713), about the same as the 2nd<br>Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.8% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.0% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.7% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | [Behemoth Bones](https://www.wowhead.com/forever/item=280065), about 1.0% less<br>Blackmaw Behemoth, Blackmaw Hold, about 33% a run | - |
| Main hand | [Alcor's Sunrazor](https://www.wowhead.com/forever/item=14555), about 1.9% less<br>auction house | [Barman Shanker](https://www.wowhead.com/forever/item=12791), about the same as the 2nd<br>Plugger Spazzring, Blackrock Depths, about 26% a run | Righteous Orb x2 |
| Off hand | [Shadowblade](https://www.wowhead.com/forever/item=2163), about 0.2% less<br>auction house | [King Mosh's Tooth](https://www.wowhead.com/forever/item=286613), about the same as the 2nd<br>world drop: the auction house, rarely listed | Righteous Orb x2 |
| Ranged/relic | *without the raids:* [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same<br>Zevrim Thornhoof, Dire Maul, about 18% a run | [Deep Jungle Rifle](https://www.wowhead.com/forever/item=280020), about 0.1% less<br>Thunderhoof, The Shaper's Terrace, about 32% a run | - |

*Hit: melee 13.3% (both hands; useful up to 27% for a dual wielder's swings).*
*Set bonuses on: Stormshroud Armor (2pc), Stormshroud Armor (3pc), Grimstitch Armor (2pc).*
*Currency: 100 Tarnished Undermine Reals.*
*1 of the 5 sets here is a close call: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)
- True BiS: [full raid](https://wowsims.com/forever/rogue/dps/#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)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Mugger's Belt without PvP, about 0.4% less.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one Thistle Tea each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 50% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Deadly Poison IV (off hand) | a chance on hit to poison the target (Deadly Poison), 30 min | +21.3% | 8 |
| Instant Poison VI (main hand) | a chance on hit to deal Nature damage (Instant Poison), 30 min | +8.7% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.2% | 14 |
| Thistle Tea | restores energy, once a pull | +2.5% | 20 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +1.5% | 14 |
| Poached Sunscale Salmon | +40 attack power, +40 ranged attack power (Well Fed), 15 min | +1.2% | 26 |
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +1.2% | 34 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Deadly Poison IV (off hand)**: Rogues make it (Poisons).
  Forever lets a stone or oil and a poison, firestone or scroll sit on one weapon together (the official simulator models both), so each hand carries both.
- **Instant Poison VI (main hand)**: Rogues make it (Poisons).
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Thistle Tea**: Cooking.
- **Ground Scorpok Assay**: A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.
- **Poached Sunscale Salmon**: Cooking.
- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Dense Sharpening Stone (main hand) | +8 weapon damage, 30 min | +1.0% | 8 |
| Juju Power | +30 Strength, 30 min | +1.0% | 18 |
| Major Frenzy Potion | +80 attack power, 30 sec, once a pull | +0.8% | 20 |
| Dense Sharpening Stone (off hand) | +8 weapon damage, 30 min | +0.5% | 8 |
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +0.4% | 34 |

<details>
<summary>Where they come from</summary>

- **Dense Sharpening Stone (main hand)**: Blacksmithing.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's Felstriker. Not raced.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.
- **Major Frenzy Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Dense Sharpening Stone (off hand)**: Blacksmithing.
  Dense Weightstone instead, if your off hand weapon is a blunt weapon (mace or staff): it does not fit this set's Distracting Dagger. Not raced.
- **Dragonbreath Chili**: Cooking.

</details>

### Shopping list for one raid night

- [ ] 8 × Deadly Poison IV
- [ ] 8 × Instant Poison VI
- [ ] 14 × Elixir of the Mongoose
- [ ] 20 × Thistle Tea
- [ ] 14 × Ground Scorpok Assay (turn-in)
- [ ] 26 × Poached Sunscale Salmon
- [ ] 34 × Juju Might (turn-in)
- [ ] 16 × Dense Sharpening Stone
- [ ] 18 × Juju Power (turn-in)
- [ ] 20 × Major Frenzy Potion
- [ ] 34 × Dragonbreath Chili

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |
| Flash Powder | Vanish |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.

The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).

</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-17: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 1 Elixir of the Mongoose, 4 Poached Sunscale Salmon, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 Ground Scorpok Assay, 2 Dense Sharpening Stone (main hand), 2 Dense Sharpening Stone (off hand), 2 Instant Poison VI (main hand), 2 Deadly Poison IV (off hand).
  - Per boss pull: 1 each of Major Frenzy Potion, Thistle Tea.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Poached Sunscale Salmon, Dragonbreath Chili, Juju Power, Juju Might, Ground Scorpok Assay.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A sharpening stone or weightstone is counted as kept through a death (the same item enchant as an oil; not checked in game). A poison is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

