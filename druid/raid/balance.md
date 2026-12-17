# Balance Druid — Raid (group)

[Druid](../README.md) > [Raid (group)](README.md) > Balance

**[Balance — Raid (34/0/17)](../research/raid/builds/balance-moonkin-sim-raid.md)** (34/0/17) — [open the talent tree](https://talentsforever.com/druid/60/5532221115001321--055313-12)

**Points with no effect on a boss:** **Dreamstate** (2; in a raid your Innervate goes to a healer, and this gives you 20% of its effect a point as well; the simulator casts Innervate only on yourself): no more useful legal talent was found for its points.

**Taken for raid utility:** **Improved Entangling Roots** (1) changes nothing the raid simulator measures: it is there for interrupt; **Natural Shapeshifter** (1) changes nothing the raid simulator measures: it is there for mana; **Subtlety** (3) changes nothing the raid simulator measures: it is there for threat.

> 🔬 Derived build: the community simulator's own preset talents (Moonkin), raced against this project's builds in a full raid, where they came out ahead. A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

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

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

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

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Balance | 34 | Starlight Wrath 5, Genesis 5, Moonglow 3, Moon and Stars 2, Nature's Majesty 2, Nature's Reach 2, Improved Entangling Roots 1, Nature's Splendor 1, Insect Swarm 1, Vengeance 5, Nature's Grace 1, Eclipse 3, Dreamstate 2, Moonkin Form 1 |
| Restoration | 17 | Heart of the Wild 5, Naturalist 5, Reflection 3, Natural Shapeshifter 1, Subtlety 3 |

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 872 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 735 | - |
| True Pre-BiS | 872 | +18.7% over Easy Pre-BiS |
| True BiS | 875 | +19.1% over Easy Pre-BiS |

*The 2nd and 3rd choices are from the earlier sets and are measured again in the next update; where a slot's best item changed since, they read "not measured again yet".*

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.5.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Waterspout Boots](https://www.wowhead.com/forever/item=18322) | Hydrospawn, Dire Maul, about 19% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Infernal Lasso](https://www.wowhead.com/forever/item=219345) | quest: Brought to Heel | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Idol of Ferocity](https://www.wowhead.com/forever/item=22397) | Lord Roccor, Blackrock Depths, about 22% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.5% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.5% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about the same as the 2nd<br>quest: Falrin's Vendetta | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same<br>Baron Rivendare, Stratholme, about 20% a run | [Rotgrip Mantle](https://www.wowhead.com/forever/item=17732), about the same as the 2nd<br>dungeon, Rotgrip, Maraudon | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.1% less<br>Immol'thar, Dire Maul, about 17% a run | [Fernpulse Jerkin](https://www.wowhead.com/forever/item=15786), about the same as the 2nd<br>quest: High Chief Winterfall | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Bracers of Prosperity](https://www.wowhead.com/forever/item=18525), about the same as the 2nd<br>dungeon, King Gordok, Dire Maul | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.3% less<br>quest: Winterfall Activity | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about 0.7% less<br>dungeon, Dark Coffer, Blackrock Depths | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about 0.4% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | [Valconian Sash](https://www.wowhead.com/forever/item=12083), about 0.6% less<br>quest: A Taste of Flame | - |
| Legs | [Luminary Kilt](https://www.wowhead.com/forever/item=11823), about 0.7% less<br>dungeon, Golem Lord Argelmach, Blackrock Depths | [Brusslehide Leggings](https://www.wowhead.com/forever/item=17751), about the same as the 2nd<br>dungeon, Razorlash, Maraudon | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.2% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about 0.9% less<br>quest: Aurius' Reckoning | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Finger | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about 0.9% less<br>quest: Aurius' Reckoning | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.6% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18470), about 0.9% less<br>quest: The Emerald Dream | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.2% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18470), about the same as the 2nd<br>quest: The Emerald Dream | - |
| Main hand | [Mastersmith's Hammer](https://www.wowhead.com/forever/item=18048), about 0.9% less<br>Goraluk Anvilcrack, Blackrock Spire, about 22% a run | [Hammer of the Fallen Thane](https://www.wowhead.com/forever/item=227935), about 1.7% less<br>quest: A Thane's Gratitude | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about the same<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run<br>*May be the best:* [Depleted Eye of Influence](https://www.wowhead.com/forever/item=275630), about 0.9% less on its stats alone (its effect is not simulated) | Essence of Air, Essence of Water |
| Ranged/relic | [Idol of Brutality](https://www.wowhead.com/forever/item=23198), about the same<br>Magistrate Barthilas, Stratholme, about 13% a run | [Idol of Shifting Tides](https://www.wowhead.com/forever/item=263411), about the same as the 2nd<br>quest: Aquatic Form | - |

*Hit: spells 7.8% (cap 17%).*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.3.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Feralheart Sash](https://www.wowhead.com/forever/item=226772) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Feralheart Headdress](https://www.wowhead.com/forever/item=226786), about 1.3% less<br>Tier 0.5 chain, sold by Deliana | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Feralheart Raiment 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.5% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.4% less (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 2.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.7% less (loses the Feralheart Raiment 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>quest: Winterfall Activity | Skin of Shadow x2 |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about 1.2% less (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | [Feralheart Girdle](https://www.wowhead.com/forever/item=226789), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.6% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Waterspout Boots](https://www.wowhead.com/forever/item=18322), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>Hydrospawn, Dire Maul, about 19% a run | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.6% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.9% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.6% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.6% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about 2.0% less<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Idol of the Moon](https://www.wowhead.com/forever/item=23197), about 0.8% less<br>world drop: the auction house | [Mystic Mushroom](https://www.wowhead.com/forever/item=249396) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 7% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 250 Tarnished Undermine Reals.*

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Feralheart Wraps](https://www.wowhead.com/forever/item=226775) | Tier 0.5 chain, sold by Deliana | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Feralheart Raiment 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.6% less (loses the Feralheart Raiment 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.5% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.4% less (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 2.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.7% less (loses the Feralheart Raiment 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>quest: Winterfall Activity | Skin of Shadow x2 |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 2.0% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Elunite Cord](https://www.wowhead.com/forever/item=272401), about the same as the 2nd<br>Pix Xizzix, Booty Bay, 100 Tarnished Undermine Reals | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.6% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Ghostweave Pants](https://www.wowhead.com/forever/item=14144), about 2.2% less<br>crafted, Tailoring | - |
| Feet | [Waterspout Boots](https://www.wowhead.com/forever/item=18322), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>Hydrospawn, Dire Maul, about 19% a run | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.1% less<br>quest: The Princess's Surprise | not raced | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.1% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.6% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.9% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.6% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Main hand | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about 2.0% less<br>Nanaya, The Shaper's Terrace, about 38% a run | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Idol of the Moon](https://www.wowhead.com/forever/item=23197), about 0.8% less<br>world drop: the auction house | [Mystic Mushroom](https://www.wowhead.com/forever/item=249396) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 8% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 325 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid loot: The Barrow Deeps, Hyjal Summit and Onyxia's Lair (open since 2026-12-09), only items Wowhead has counted from a kill in Forever (some bosses have none yet); the Abyssal lords of Silithus can't be killed yet as far as we know. Chances come from the first days' kills and will move.* Average item level 62.4. Here it differs from True Pre-BiS outside the raid slots, in Finger (Channeler's Ring), Trinket (Briarwood Reed): the True BiS make chose them with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dreamsap Wristguards](https://www.wowhead.com/forever/item=278542) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 5 of 13 kills | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Feralheart Sash](https://www.wowhead.com/forever/item=226772) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Feralheart Headdress](https://www.wowhead.com/forever/item=226786), about 1.3% less<br>Tier 0.5 chain, sold by Deliana | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Feralheart Raiment 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.4% less (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 2.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | *without the raids:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.7% less (loses the Feralheart Raiment 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>quest: Winterfall Activity | Skin of Shadow x2 |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about 1.2% less (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | [Feralheart Girdle](https://www.wowhead.com/forever/item=226789), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.6% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Waterspout Boots](https://www.wowhead.com/forever/item=18322), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>Hydrospawn, Dire Maul, about 19% a run | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.1% less<br>quest: The Princess's Surprise | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about 0.1% less<br>quest: The Princess's Surprise | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.9% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about the same as the 2nd<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.6% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about the same as the 2nd<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.6% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about 2.0% less<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Idol of the Moon](https://www.wowhead.com/forever/item=23197), about 0.8% less<br>world drop: the auction house | [Mystic Mushroom](https://www.wowhead.com/forever/item=249396) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 9.1% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 250 Tarnished Undermine Reals.*

</details>

**True BiS without PvP rewards** (the set most players can wear now):

This set differs from True Pre-BiS outside the raid slots, in Waist (Feralheart Sash), Finger (Songstone of Ironforge), Trinket (Briarwood Reed): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Feralheart Cowl](https://www.wowhead.com/forever/item=226773) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Feralheart Spaulders](https://www.wowhead.com/forever/item=226778) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Astral Veil](https://www.wowhead.com/forever/item=278539) *(a raid reward)* | Vaelorian, Hyjal Summit, about 7.4% a kill | - |
| Chest | [Feralheart Vest](https://www.wowhead.com/forever/item=226776) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dreamsap Wristguards](https://www.wowhead.com/forever/item=278542) *(a raid reward)* | Elder Minderel, Hyjal Summit, seen in 5 of 13 kills | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Feralheart Hands](https://www.wowhead.com/forever/item=226777) | Tier 0.5 chain, sold by Deliana | [Enchant Gloves - Arcane Power](https://www.wowhead.com/forever/spell=1213626) |
| Waist | [Feralheart Sash](https://www.wowhead.com/forever/item=226772) | Tier 0.5 chain, sold by Deliana | - |
| Legs | [Ironfeather Leggings](https://www.wowhead.com/forever/item=252486) | crafted, Leatherworking | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Feralheart Galoshes](https://www.wowhead.com/forever/item=226774) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, Booty Bay, 125 Tarnished Undermine Reals | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Dream's Divide](https://www.wowhead.com/forever/item=279513) *(a raid reward)* | Steelbark Ancient, Hyjal Summit, about 3.0% a kill | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Ancient Cornerstone Grimoire](https://www.wowhead.com/forever/item=17067) *(a raid reward)* | Onyxia, Onyxia's Lair, about 9.3% a kill | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Swarming Idol](https://www.wowhead.com/forever/item=272430) | Pix Xizzix, Booty Bay, 50 Tarnished Undermine Reals | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about 1.6% less (loses the Feralheart Raiment 6-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 2.6% less (loses the Feralheart Raiment 6-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 2.4% less (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Back | *without the raids:* [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.1% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 1.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 2.8% less (loses the Feralheart Raiment 6-piece bonus)<br>Immol'thar, Dire Maul, about 17% a run | - |
| Wrist | *without the raids:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 1.7% less (loses the Feralheart Raiment 6-piece bonus)<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>quest: Winterfall Activity | Skin of Shadow x2 |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405), about 1.2% less (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 1.6% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Ghostweave Pants](https://www.wowhead.com/forever/item=14144), about 2.2% less<br>crafted, Tailoring | - |
| Feet | [Waterspout Boots](https://www.wowhead.com/forever/item=18322), about 2.0% less (loses the Feralheart Raiment 6-piece bonus)<br>Hydrospawn, Dire Maul, about 19% a run | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd (loses the Feralheart Raiment 6-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about 0.1% less<br>Pix Xizzix, Booty Bay, 75 Tarnished Undermine Reals | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.9% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about the same as the 2nd<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.6% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744), about the same as the 2nd<br>Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | *without the raids:* [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.6% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about 2.0% less<br>Nanaya, The Shaper's Terrace, about 38% a run | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | *without the raids:* [Obsidian Bauble](https://www.wowhead.com/forever/item=18316), not raced<br>Pusillin, Dire Maul, about 21% a run | not raced | Essence of Air, Essence of Water |
| Ranged/relic | [Idol of the Moon](https://www.wowhead.com/forever/item=23197), about 0.8% less<br>world drop: the auction house | [Mystic Mushroom](https://www.wowhead.com/forever/item=249396) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 9.1% (cap 17%).*
*Set bonuses on: Feralheart Raiment (2pc), Feralheart Raiment (3pc), Feralheart Raiment (4pc), Feralheart Raiment (5pc), Feralheart Raiment (6pc).*
*Currency: 175 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/druid/balance/#eJzEVk1sFOUb32d2Ovv22UK3L//8HV4tfVopaZZSt1tWKxy6YDRgaErABCUmMt19tzMyO7OZmbo08YDx4BcBJB4EOSB6ICRI3HgALn7FBPXgx8GzwQMkBgMYSawxmne2WxZsIhfie9h953l+z2+e7wyuZJABEwiGYA/YUIP9AK8CnADgXbFKU6pxEB8tY6lMWsxiiv1xBsxrKzDFXj4L5jtF1NmJI4BJdnk3ptjvb/SYNwFT7NPDYF7fiEn2xQzq7JvjgAa7UVGGOjtySOH/slBn754F1Nl3Hy7DJDtcRYMdqJpvFzHFDhwC8+pG1NmfH8DA6sxFZ+iqu/3gSXgdkudPdR8D7fKm05C6/F73Aeegcw3On+rezGKPoQgXNLNQGMvn86Ojo4VcbnQsP7puXa5QGBsdu6jBt1r6kvZ1GtdiSnRgMnPdHaCG1ss0bqCOWi4UPfPGcuxy5RxFPtUDK7JxB45g5/e6gTo7f33bJSBctUNaZdom51zHk8MU2dKjXQpLUd0pybvg3I0P3g3RWEPLMeD9DW1VGx+fN7pxWeyc8rI267qiE1PYkRvJFUJ85u648w3tIQZ8SV+b3BXXmbGjNmq+i2+YtDyLan7k+B7NemUZ0HhukKqWZw2TH9kyqDuhpMiW5Fcq0gudF+QCXKzEnmw3S3JtOiFS2IHJ8dyg0FEzTc6EEd8EHxZZJL4KO08yA/XMqRNwp9UjuUGxoOJZMYR9vBfZSabqeXN6KXBTw3WhbUjwXnH/nZj1TUL2y0/AjwPfWiA/oKofSIqsYEZG4bASrCffK0ma9H2v4gSSLK9MW71QliLaWbeCKlmBJN8jy3XJr6gMVMUUPiY2YSa7nBk8eQkSqukQCriOr42l0CZdj3jBSGHHELKft2H6gsHQGOpgb34OQt2SbP4V4H2iF3k2w3SuPZlQctTzI4VQtOx4v+iLmTtiQNyB4+Hm9II6o4sEHxC0BKSr9bYY8xrwys7ICuJI67bjSnq85Dq1UJIT0mxthJ6yJZVsWdpLdcuJQqr4AVkUzHqe483Qom3kk2t55WEKHZU9J6KwJr1ySBaVbJVd0Yf/mzd6sFs2+Z+zLa/syiAOyWBvTfK06IwfGDs3aSazv8K/tTav8KktzoxNU4Hqz51756b9wFPFceeGVYlUd1acIIwo8OsjNNWUNIcj8OshOZEK0/eo5Ptu2a97YkXbChAL/9zhz6o0RHW/zXhDG70KPaTnZ8OIrEokg1il5jV2mkJZ8r0yhZEVRCFZYZulylFb3Hlx+1ByPK0t6gp3LAO+uqH1M+B4bBGzxFznn7h9J/GHG9oYAz7Y0AZi49Si8VILJ+69Qq4a5l/8R+24I2bisUw3gKHOPv7NNAGXD3Qh3oBWXXGIr0Ez+39m8PRnt2DNEcnfhhTcRPwKWv60dMq3K9pFuKaVX0om4jNSnI4XCSYGDiU7lSSxv1LsaSlXHjuqzpcT/ZX4/DCRv6KZOk1kP9ES/8mJiq3bPT1rztzz9zwa/+54v7hpQVDco74njkL8kPhxIptk5+7b/MCtz44cjEMRtsB2eBpsqME+2Kf/PQBSVslb)
- True Pre-BiS: [full raid](https://wowsims.com/forever/druid/balance/#eJzEVk9sFGUU3zc7nfn6tmW3H0aHT0tfKyXNUup2y2qFQ5caDRiaEjBBjYlMd7/tjExnNjNTlyYe8OTfoCYmhsqBoAdClMPGKHDRSGJQL41Rol40NQaSRgIaPfSimdluWbCJXIjfYfeb937vN+9/BjcwyIABBANwECyowhGAlwFOAPCOWKVEqlEQn3QyPZMSh1Fn3y11GtfWo84W3wFjvogq+3GpE1X27kIGdfb9UqfxwTjq7LVjYFzfgTr7YanT+GkHquzbpU7U2RcfpRvmlxpIlV04A5hkf5uoso8XMphkb86gzn49DsbVHZhAlZ1ZyPRtyly0B35z9h49Ca9C8typ9Dwol3eeBv3ye+nX7aP2NTh3Kj3OYqehCOcVo1AYyefzw8PDhVxueCQ/vHVrrlAYGR65qMCCklpUvk7hFtRFGyYz150+qivdTOEaqqjkAtG1rK3DDkfOUehRzTdDC/fhELZ/o2qosnPX9ywC4cZ90izTHjnn2K4cpNCSLh2IsBTW7JK8Dc6n8f7bIRqpKzkGvLeubGzh48taGjtj5yIvq7OOI9pRx7bcUK4Q4FO3x52vKw8w4Gv62uCuOPa0FbZQ8wN8+4TpmlT1QttzadYtS59Gc/00Y7rmIHmhJf2aHUgKLUlepSLdwH5ersDFBuzKplmSK1MJoWMbJkdz/UJFxTA4E1p8E3xQZJH4Rmw/yTRUM6dOwK1WD+X6xYqKZ8UA9vBuZCdZVM+/ptYCNzRcFcr2BO8W996K2dYgZFd/AX4c+O4CeT7NeL6k0PSnZRgMRoJt5LklSROe51ZsX5Lplmm3G8hSSPtrpj9Dpi/Jc8l0HPIqUQZmxCQ+InZiJruOaTy5CImo6RAKuJVviaXQIt2GeF7TsW0A2dIeTJ3XGGoDbeytCyCiW5ItvwS8R3Qjz2aYypXHE5Ec1fxQIRBNO94remLmthgQd+BoMJ5aUWdUkeB9gtaAdDTfFmNeAV7ZH5p+HGnNsh1Jj5YcuxpIsgOarQ7RE5akkiVLh6hm2mFAFc8nk/xZ17XdaVq1DT1yTLc8SIEdZc8OKahKtxyQSSUryq7owbuWtS5Mywb/s5bplh3pxyFp7O0JnhLt8QNjZyeMZPYP+K/W5hU+ucuetmjSj/pz/6G5Kc93o+I4c4NRiaLurNh+EJLv1YZosiFpDIfv1QKywyhMz6WS5zllr+aK9S0rQKz8c5s/E6UhrHktxttb6KPQA3puNgjJrITSj1XRvMZOUyBLnlumIDT9MCAzaLGMctQSd17cPJQcTyurusIty4Bvqiu9DDjOr2LWmOv8YzfvJP5gXRlhwPvrSl9srK8ar7Vw4t4r5GaC/Av/qh23xXQ8lqk6MFTZp38aBuC6vg7E36FZVxzgm9HI3s00nvr8BqwxIvmbkIIbiF9B05+mLvLtinIRrinlF5OJ+AwVp+JFgom+N5LtkSRxpFLsaio3zB+LzpdjvZX4XBrLX1EMlcaynymJ/+WExebtjp7NH97x9zwc/+57v7hzRVA8GH1SHIP4IfHzWDbJzt4zft+NL48cjEIRdsFeeBIsqMJhOKz+MwDGn81G)
- True BiS: [full raid](https://wowsims.com/forever/druid/balance/#eJzEVk9oHGUU3zc7mfnyNuluvopOP03zEpsStmncbLoa20O2EaWVhpRWqIpgJ7vfZsZOZpaZiduAh+jFv1QEURp6KNVDKdrDItL2oliQqpcgWtSLEpEWgqVV9JCTzGw23daAvRS/w+437/3eb95/BjcxyIABBANwGCyowjzAawAnAXhHrFIi1SiIc51Mz6TEHOrs++VO4/pG1NnS+2AsFFFlPy13osrenO9Cnf2w3Gl8NI46OzbfZdzYhTr7cbnT+HkXquy75U7U2ZefpBvmlxtIlV08C6iy9xYzqLJPFzOYZK9I1NlvJ8C4tgsTqLKzi5m+LZlL9sDvzv5jp+ANSJ4/nV4A5cruM6Bf+SD9ln3Mvg7nT6fHWew1FOGCYhQKI/l8fnh4uJDLDY/kh7dvzxUKI8MjlxRYVFJLyjcp3Ia6aMNk5obTR3WlmylcQxWVXCC6VrQN2OHIOQo9qvlmaOEBHML2b1UNVXb+xr4lINx8QJpl2ifnHNuVgxRa0qVDEZbCml2Sd8D5LD54J0QjdSXHgPfWlc0tfHxFS2Nn7FzkZXXWcUQ76tiWG8oVAnzmzrjzdeUhBnxdXxvcFceetsIWan6I75wwXZOqXmh7Ls26ZenTaK6fZkzXHCQvtKRfswNJoSXJq1SkG9gvylW42IRd2TRLcmUqIXRsw+Rorl+oqBgGZ0KLb4IPiiwS34ztp5iGaub0Sbjd6pFcv1hV8awYwB7ejewUi+r599R64IaGq0LZmeDd4v7bMTsahOzar8BPAN9bIM+nGc+XFJr+tAyDwUiwgzy3JGnC89yK7Usy3TLtdQNZCulgzfRnyPQleS6ZjkNeJcrAjJjEx8RuzGQ3MI0nlyARNR1CAbfzbbEUWqQ7EC9oOrYNIFveh6kLGkNtoI29cxFEdEuylVeB94hu5NkMU7nyZCKSo5ofKgSiacd7RU/M3BYD4g4cDcZTq+qMKhK8T9A6kI7m22LM68ArB0PTjyOtWbYj6fGSY1cDSXZAs9UhesqSVLJk6QjVTDsMqOL5ZJI/67q2O01rtqFHjumWBymwo+zZIQVV6ZYDMqlkRdkVPXjPitaFadngf94y3bIj/Tgkjb07wVOiPX5g7NyEkcz+Cf/V2rzCJ/fY0xZN+lF/HjwyN+X5blQcZ24wKlHUnRXbD0LyvdoQTTYkjeHwvVpAdhiF6blU8jyn7NVcsbFlBYjVf27z56I0hDWvxXhnC30UekAvzAYhmZVQ+rEqmtfYaQpkyXPLFISmHwZkBi2WUY5a4s6LW4eS4xllTVe4bRnwLXWllwHHhTXMOnOdf+LWncQfrisjDHh/XemLjfU14/UWTtx7hdxMkH/pX7XjtpiOxzJVB4Yq++wvwwDc0NeB+Ac064oDfCsa2XuZxlNf3IQ1RiR/C1JwA/FraPrT1EW+XVUuwXWl/HIyEZ+h4lS8SDDR93ayPZIk5ivFrqZy08Lx6Hw11luJz+Wx/FXFUGks+7mS+F9OWGze7urZ+vFdf8+j8e+BD4u7VwXFw9E3xXGIHxK/jGWT7Nx94w/c/PTIwSgUYQ/sh6fBgiochaPqPwMAu8jM5A==)

</details>

> **Notes on the lists**
>
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, about 0.7% less.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain; the flask alone is worth about 15%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-17 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +14.9% | 2 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +3.1% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.5% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +2.1% | 8 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.8% | 14 |
| Major Spellblasting Potion | +47 spell damage, 30 sec, once a pull | +1.3% | 20 |
| Elixir of Nature Power | +40 nature damage, 1 hour | +1.3% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance, or Pix Xizzix sells it in Booty Bay for 50 Tarnished Undermine Reals.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Major Spellblasting Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Elixir of Nature Power**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.5% | 14 |

<details>
<summary>Where they come from</summary>

- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 14 × Elixir of the Mongoose
- [ ] 20 × Major Spellblasting Potion
- [ ] 14 × Elixir of Nature Power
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
  - Brilliant Wizard Oil needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of Nature Power, Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of Nature Power, 1 Elixir of the Mongoose, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 Major Spellblasting Potion.
  - Per death, to put back: 1 each of Elixir of Nature Power, Elixir of the Mongoose, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil stays on the weapon through a death (checked in game).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Balance — Raid (38/0/13)](../research/raid/builds/balance-eclipse-preset-raid.md) (38/0/13, 867 DPS in a full raid) — [open the talent tree](https://talentsforever.com/druid/60/5532223115221301--5053-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427; raid numbers: the official wowsims/forever simulator at 3e9640d (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The loot of the raids opened on 2026-12-09 holds none on Wowhead's Forever pages (read 2026-12-11). Do not hand-edit.*

*Numbers and gear lists come from the official wowsims/forever simulator at 3e9640d89 (game client 1.60.1.71346 with hotfixes to push 115028, 2026-12-14), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

