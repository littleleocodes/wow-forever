# Shadow Priest — Raid (group)

[Priest](../README.md) > [Raid (group)](README.md) > Shadow

**✅ Recommended** for raid (the best priest spec here, or within 3% of it).

**[Shadow — Raid](../research/raid/builds/shadow-ml-raid.md)** (16/0/35) — [open the talent tree](https://talentsforever.com/priest/60/005305201--50552001201312251-12)

**Points with no effect on a boss:** **Spirit Tap** (5) is a tier point for **Devouring Contagion**; **Vampiric Embrace** (1) is needed for **Shadowform**.

**Taken for raid utility:** **Martyrdom** (2) changes nothing the raid simulator measures: it is there for its protection from pushback; **Silence** (1) is not in the rotation: it is there for its interrupt, which the raid simulator does not measure; **Silent Resolve** (3) changes nothing the raid simulator measures: it is there for its threat cut.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Mind Blast**.

**Keep up all fight:** **Shadowform**.

**Talents with no line below:** **Vampiric Embrace**: taken because Shadowform requires it.

**Then press the first one that is ready**, top to bottom:

1. **Shadow Word: Pain** (timing: see below)
2. **Devouring Plague**: keep it on the target
3. **Mind Blast**
4. **Shadow Word: Death**
5. **Inner Focus**, then straight away **Mind Flay**; no global cooldown, so press it alongside the others
6. **Mind Flay** (timing: see below)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Shadow in a raid is **Shadowform** before the pull, **Shadow Word: Pain** and **Devouring Plague** kept on the boss, **Mind Blast** and **Shadow Word: Death** each time they are ready, and **Mind Flay** in every gap; the list is the official simulator's own. The best priest damage page: 920 DPS in a full raid.

**Why it works**

- **Shadowform** is what makes the spec work: 10% more Shadow damage, half the mana cost on every Shadow spell, a doubled critical strike bonus and 15% less physical damage taken. You cannot cast heals in it.
- **Shadow Word: Pain** (8 casts, 19%) comes first: 762 damage over 18 seconds, 24 with **Improved Shadow Word: Pain**, for one global cooldown; the list recasts it only once it has run out (its timing, the rotation's “SWP Refresh”: the dot is not on the target), never early. Every Shadow spell also stacks **Shadow Weaving** on the target (3% more Shadow damage from you per stack, up to 5, for 15 seconds), so steady casting keeps it full.
- **Devouring Plague** (8 casts, 11%) next, whenever it is not on the boss: 848 damage over 24 seconds that heals you for what it deals; **Devouring Contagion** halves its 985 mana.
- **Mind Blast** whenever it is ready (22 casts, 18%): 477-503 damage, its cooldown 2.5 seconds shorter with **Improved Mind Blast**. Then **Shadow Word: Death** on its 18-second cooldown (9 casts, 8%): 444-472 damage, instant.
- **Mind Flay** fills every gap and is 43% of your damage (37 casts), channelled in full (its timing, the rotation's “MF3”: stop only after the third tick): 390 damage over 3 seconds for 205 mana (102 in **Shadowform**), each tick 35% stronger than the last with **Improved Mind Flay**, and **Darkness** adds 10% to everything. **Inner Focus** makes the next spell free, and the official list spends it on a **Mind Flay** (about once a fight).
- In a full raid the simulator's priest uses two Demonic Runes a fight for mana; the potion in the page's sets is a Major Spellblasting Potion (spell power), not a mana potion.

**Caveats**

- **Shadow Word: Death** hits you for 30% of your maximum health every time the target survives it (the 2026-11-02 patch tripled the backlash), about 9 times in a 3-minute fight: nearly three health bars that your healers pay for. The damage numbers ignore that. **Devouring Plague** heals a little of it back.
- **Mind Blast** causes a lot of threat (its tooltip says so) and comes right after your two dots. In the first seconds of a fight or after a tank swap, hold it until the tank is ahead.
- When you must move, **Mind Flay** and **Mind Blast** stop: use the instants, **Shadow Word: Death**, **Devouring Plague** and **Shadow Word: Pain** if it fell off. **Shadow Weaving** drops after 15 seconds without a Shadow spell.
- In a long fight the mana runs out: in the last fight-length run (training dummy, your own buffs, the simulator at 03b1a2c1e, 2026-11-24, before client 1.60.1.71309; not repeated since) this build did 598 damage a second over 3 minutes and 486 over 6, 19% less ([the run's own table](../research/raid/raidsim/shadow-dps-environments.md)).
- With about 50 haste rating or more (none of the lists below has any), the rotation without **Mind Flay** clipping is as good or better: +0.4% at 50, +0.5% at 100.

**When to change it**

- If your healers struggle, save **Shadow Word: Death** for the last 20% of the boss's health: fewer casts, and on a kill no backlash for them to heal. You give up a few percent of damage.
- With adds up, keep **Shadow Word: Pain** on the ones that live longest and **Devouring Plague** on one that dies first: **Devouring Contagion** makes the plague jump to two nearby enemies when its target dies. The simulator fights one target.
- **Vampiric Embrace** has no line because the simulator counts only damage: on the boss, for 30 seconds your party heals for 20% of your Shadow damage, for 40 mana and one global cooldown.
- Out of mana in a long fight: **Dark Sacrifice** (an Undead racial spell, so only Undead priests have it) turns 1,600 of your health over 15 seconds into 1,600 mana plus your Spirit, once every 10 minutes; the full list holds it below **Mind Flay**, so it only fires when you cannot afford a **Mind Flay**.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Discipline | 16 | Twin Disciplines 5, Mental Strength 5, Inner Focus 1, Martyrdom 2, Silent Resolve 3 |
| Shadow | 35 | Shadow Focus 5, Improved Mind Blast 5, Improved Shadow Word: Pain 2, Mind Flay 1, Improved Mind Flay 2, Vampiric Embrace 1 (needed for Shadowform), Shadow Weaving 3, Devouring Contagion 2, Early Demise 2, Darkness 5, Shadowform 1, Silence 1, Spirit Tap 5 (tier point: needed to reach Devouring Contagion) |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-11-03 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 920 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 826 | - |
| True Pre-BiS | 920 | +11.4% over Easy Pre-BiS |
| True BiS | 922 | +11.6% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.5.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Scepter of the Unholy](https://www.wowhead.com/forever/item=13349) | Baron Rivendare, Stratholme, about 14% a run | [Enchant: Fiery Blaze](https://www.wowhead.com/forever/item=5421) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Crown of the Ogre King](https://www.wowhead.com/forever/item=18526), about 1.2% less<br>dungeon, King Gordok, Dire Maul | - |
| Neck | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.2% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about the same as the 2nd<br>quest: Falrin's Vendetta | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.3% less<br>Baron Rivendare, Stratholme, about 20% a run | [Deadwalker Mantle](https://www.wowhead.com/forever/item=14538), about the same as the 2nd<br>Rattlegore, Scholomance, about 14% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same as the 2nd<br>Magister Kalendris, Dire Maul, about 15% a run | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 0.7% less<br>Immol'thar, Dire Maul, about 17% a run | [Robes of the Royal Crown](https://www.wowhead.com/forever/item=11924), about 1.1% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about the same as the 2nd<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.2% less<br>quest: Winterfall Activity | [Gordok's Handwraps](https://www.wowhead.com/forever/item=18369), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about 0.5% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589), about the same as the 2nd<br>Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.7% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Maleki's Footwraps](https://www.wowhead.com/forever/item=18735), about the same as the 2nd<br>dungeon, Maleki the Pallid, Stratholme | - |
| Finger | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about 1.4% less<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about the same as the 2nd<br>Postmaster Malown, Stratholme, about 18% a run | - |
| Finger | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about 1.4% less<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about the same as the 2nd<br>Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.7% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about the same as the 2nd<br>quest: Holy Bologna: What the Light Won't Tell You | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.5% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about the same as the 2nd<br>quest: Holy Bologna: What the Light Won't Tell You | - |
| Main hand | [Blade of the New Moon](https://www.wowhead.com/forever/item=18372), about the same<br>Immol'thar, Dire Maul, about 18% a run | [Witchblade](https://www.wowhead.com/forever/item=13964), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | - |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.2% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Woestave](https://www.wowhead.com/forever/item=20082), about 0.1% less<br>quest: Blood of Morphaz | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 3.8% (cap 17%).*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) | Grand Crusader Dathrohan, Stratholme, about 17% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Zarla's Snack Pouch](https://www.wowhead.com/forever/item=276744) | Blazeroar, Alcaz Prison, about 33% a run | - |
| Main hand | [Scepter of the Unholy](https://www.wowhead.com/forever/item=13349) | Baron Rivendare, Stratholme, about 14% a run | [Enchant: Fiery Blaze](https://www.wowhead.com/forever/item=5421) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Crown of the Ogre King](https://www.wowhead.com/forever/item=18526), about 1.2% less<br>dungeon, King Gordok, Dire Maul | - |
| Neck | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.2% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about the same as the 2nd<br>quest: Falrin's Vendetta | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.3% less<br>Baron Rivendare, Stratholme, about 20% a run | [Deadwalker Mantle](https://www.wowhead.com/forever/item=14538), about the same as the 2nd<br>Rattlegore, Scholomance, about 14% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Deep Woodlands Cloak](https://www.wowhead.com/forever/item=19121), about the same as the 2nd<br>quest: Wanted: Vile Priestess Hexx and Her Minions | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 0.7% less<br>Immol'thar, Dire Maul, about 17% a run | [Robes of the Royal Crown](https://www.wowhead.com/forever/item=11924), about 1.1% less<br>dungeon, Emperor Dagran Thaurissan, Blackrock Depths | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Funeral Cuffs](https://www.wowhead.com/forever/item=12626), about the same as the 2nd<br>dungeon, Shadow Hunter Vosh'gajin, Blackrock Spire | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.2% less<br>quest: Winterfall Activity | [Gordok's Handwraps](https://www.wowhead.com/forever/item=18369), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about 0.5% less<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589), about the same as the 2nd<br>Solakar Flamewreath, Blackrock Spire, about 17% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.7% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Maleki's Footwraps](https://www.wowhead.com/forever/item=18735), about the same as the 2nd<br>dungeon, Maleki the Pallid, Stratholme | - |
| Finger | [Advisor's Ring](https://www.wowhead.com/forever/item=19518) **PvP**, about 1.4% less<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about the same as the 2nd<br>Postmaster Malown, Stratholme, about 18% a run | - |
| Finger | [Advisor's Ring](https://www.wowhead.com/forever/item=19518) **PvP**, about 1.4% less<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392), about the same as the 2nd<br>Postmaster Malown, Stratholme, about 18% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.7% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about the same as the 2nd<br>quest: Holy Bologna: What the Light Won't Tell You | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.5% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18469), about the same as the 2nd<br>quest: Holy Bologna: What the Light Won't Tell You | - |
| Main hand | [Blade of the New Moon](https://www.wowhead.com/forever/item=18372), about the same<br>Immol'thar, Dire Maul, about 18% a run | [Witchblade](https://www.wowhead.com/forever/item=13964), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 13% a run | - |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.2% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Woestave](https://www.wowhead.com/forever/item=20082), about 0.1% less<br>quest: Blood of Morphaz | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 3.8% (cap 17%).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.8.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691) | Vectus, Scholomance, about 3.9% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less (loses the Vestments of the Virtuous 3-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about the same<br>Cannon Master Willey, Stratholme, about 20% a run | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.6% less (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.1% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.6% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.4% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.5% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about 0.3% less<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.2% less (loses the Vestments of the Virtuous 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about the same as the 2nd (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Band of Crimson Light](https://www.wowhead.com/forever/item=274295), about 0.7% less<br>dungeon, Herod, Scarlet Monastery | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Woestave](https://www.wowhead.com/forever/item=20082), about the same as the 2nd<br>quest: Blood of Morphaz | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691) | Vectus, Scholomance, about 3.9% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less (loses the Vestments of the Virtuous 3-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about the same<br>Cannon Master Willey, Stratholme, about 20% a run | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.6% less (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.1% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.6% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.4% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.5% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about 0.3% less<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.2% less (loses the Vestments of the Virtuous 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about the same as the 2nd (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Band of Crimson Light](https://www.wowhead.com/forever/item=274295), about 0.7% less<br>dungeon, Herod, Scarlet Monastery | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Woestave](https://www.wowhead.com/forever/item=20082), about the same as the 2nd<br>quest: Blood of Morphaz | - |

*Hit: spells 2% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691) | Vectus, Scholomance, about 3.9% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) (Horde; Alliance: [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563)) | quest: The Princess Saved? | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563)) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023) | Nanaya, The Shaper's Terrace, about 38% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about the same (loses the Vestments of the Virtuous 2-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less (loses the Vestments of the Virtuous 2-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about the same<br>Cannon Master Willey, Stratholme, about 20% a run | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.6% less<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about the same as the 2nd<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.1% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | *without Tailoring:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.6% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.4% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.8% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.7% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about 1.0% less<br>crafted, Tailoring | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.3% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Felcloth Pants](https://www.wowhead.com/forever/item=14107), about the same as the 2nd<br>crafted, Tailoring | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about 0.2% less (loses the Vestments of the Virtuous 2-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about the same as the 2nd (loses the Vestments of the Virtuous 2-piece bonus)<br>crafted, Tailoring | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Band of Crimson Light](https://www.wowhead.com/forever/item=274295), about 0.7% less<br>dungeon, Herod, Scarlet Monastery | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about the same as the 2nd<br>Mother Smolderweb, Blackrock Spire, about 24% a run<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Woestave](https://www.wowhead.com/forever/item=20082), about the same as the 2nd<br>quest: Blood of Morphaz | - |

*Hit: spells 1% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.0.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less (loses the Vestments of the Virtuous 3-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | *without the raids:* [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | [Mantle of Conviction](https://www.wowhead.com/forever/item=273922), about 0.4% less (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.1% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.6% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.3% less<br>crafted, Tailoring | [Gloves of Conviction](https://www.wowhead.com/forever/item=273921), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.5% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.3% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Treads of Conviction](https://www.wowhead.com/forever/item=273923), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Vestments of the Virtuous 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Band of Crimson Light](https://www.wowhead.com/forever/item=274295), about 0.7% less<br>dungeon, Herod, Scarlet Monastery | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Woestave](https://www.wowhead.com/forever/item=20082), about the same as the 2nd<br>quest: Blood of Morphaz | - |

*Hit: spells 3% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: For All To See | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Mokvar | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Mokvar | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Don Rodrigo's Band](https://www.wowhead.com/forever/item=21563) **PvP** | battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less (loses the Vestments of the Virtuous 3-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | *without the raids:* [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | [Mantle of Conviction](https://www.wowhead.com/forever/item=273922), about 0.4% less (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.1% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.6% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.3% less<br>crafted, Tailoring | [Gloves of Conviction](https://www.wowhead.com/forever/item=273921), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.5% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.3% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Treads of Conviction](https://www.wowhead.com/forever/item=273923), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Vestments of the Virtuous 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Band of Crimson Light](https://www.wowhead.com/forever/item=274295), about 0.7% less<br>dungeon, Herod, Scarlet Monastery | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023), about the same as the 2nd<br>Nanaya, The Shaper's Terrace, about 38% a run | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Woestave](https://www.wowhead.com/forever/item=20082), about the same as the 2nd<br>quest: Blood of Morphaz | - |

*Hit: spells 3% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*

</details>

</details>

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

This set also differs from True Pre-BiS outside the raid slots, in Shoulders (Virtuous Epaulets): the True BiS make chose it with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Virtuous Cowl](https://www.wowhead.com/forever/item=226957) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Virtuous Epaulets](https://www.wowhead.com/forever/item=226955) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Virtuous Slippers](https://www.wowhead.com/forever/item=226959) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) (Alliance; Horde: [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), the same stats) | quest: The Princess's Surprise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Main hand | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023) | Nanaya, The Shaper's Terrace, about 38% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>General Drakkisath, Blackrock Spire, about 22% a run | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less (loses the Vestments of the Virtuous 3-piece bonus)<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | *without the raids:* [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.1% less<br>Cannon Master Willey, Stratholme, about 20% a run | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring | [Mantle of Conviction](https://www.wowhead.com/forever/item=273922), about 0.4% less (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.1% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314), about the same as the 2nd<br>Ras Frostwhisper, Scholomance, about 2.3% a run | - |
| Wrist | *without Tailoring:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.6% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.3% less<br>crafted, Tailoring | [Gloves of Conviction](https://www.wowhead.com/forever/item=273921), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.8% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about the same as the 2nd<br>crafted, Tailoring | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.3% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Pants of Conviction](https://www.wowhead.com/forever/item=273920), about the same as the 2nd<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Feet | [Treads of Conviction](https://www.wowhead.com/forever/item=273923), about the same (loses the Vestments of the Virtuous 3-piece bonus)<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd (loses the Vestments of the Virtuous 3-piece bonus)<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same<br>Darkmaster Gandling, Scholomance, about 11% a run | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about 0.4% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Band of Crimson Light](https://www.wowhead.com/forever/item=274295), about 0.7% less<br>dungeon, Herod, Scarlet Monastery | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.5% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.4% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.1% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Woestave](https://www.wowhead.com/forever/item=20082), about the same as the 2nd<br>quest: Blood of Morphaz | - |

*Hit: spells 3% (cap 17%).*
*Set bonuses on: Vestments of the Virtuous (2pc), Vestments of the Virtuous (3pc).*
*Currency: 200 Tarnished Undermine Reals.*
*2 of the 11 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9sFGUUnzd/37zZlukn3Z1+rbBsCGnWtJmd7WotJl1QsZqiTZEg6IEWdtnWbRc6kPYIejFIStNDDWgiIZo0TaDGAxGjiX+T6sWGg2fDBTQhafdQ4nLQfLOzuyX+uRFeNjvzfb/33u+993vJUAeCDQ7EoROOQgFOwlmA9wCuACwCsEiAygLtBX7dRLQ1fooMfHANnLUnyMB3l8H5MEsqXpkHUvDOETLwz/dbnA0gA7+dA2d9Nyn44wlS8ZePgHQs50WggtffIgX/GiEFz42SgnMTpOLXi0AaflpwdpKBFy6Cc08El4uJp+yVsc57RXdjdGj2KpwH5ebilnmQN0Yvg3xnzxLoF8Y+G5gdW4Obi1v2YlA0ZOFLebvrZjzxc910V7or46bEe8pLp9Ku52ZSKzKsytZt+SuDGBlcI8VeLyYM0kjpSvu0g6JEFd0g7fWpUrHIkfROHdcWoOESJZMbpHWa+P3BhEkGaV2p7ozPYryVIgki/Bw0UnB9RiTH9RnWztuoqaIT4QsjU2/HD4wcC9JqOPdgP+PcoeaKbpH56tiJwun4i8U810nFD8qDLMq3hsW8NFmayAX3y+VBZvPm22CR+XypVDxemp70mcrlPok9ydvJruhNZB04NBQfzuWncn4hqBVx9iDr4JyaExEiT9DruLoAYX+rC8As3miLRTgFkIo/3H+NWQg8GBXemGav8AF6jvXRtmQHasz6Qxd+Bv6+ADw86Hh/HshJRlFntAS1pKJ8knt8Xg9g7Qg85rVWdcCPfaJNYNu/QUFuMdF3IFo78ggnwoqukbJ/X9pRkonNoyGOgtm+sWozs9qGPTfhbWuowVjSRpXJRyTBTqrYHW83tbw8OZmbiu8rHTvjx4fPFHM+28V2Vid4td4ViWCdyX1hcE93xvc6HlKANSUsMr2aDt7WcLmYdUut75c3vWkD2DgrkHlLDReB3mSHSTkPUjhUc7yWSyhGSsr1qZc/TW3JmBj5eEPeOlyFrCVoYIEcvb53KlwvVmD5GulyeZAOs0NV0liy9WHSMJKe4ZmazOP/yPt/lNsDpZiIBWb9rNSVFeoQpKsO3n86eHflFViTj59TpMB6st+BymWSEhcVU1xIZ/PZFvGUpO5s2+VLwn7q35EP7Nd+767sqPH+5Dey9FjsdLb29kht17VHzvNs8D/8SXZPeJE9Kj4mlyA4SL/1JxX8IrZ30zfHhV7IwgAMwRtQgJMwAzPq3wMAy5IILg==)
- True Pre-BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9sG9UT3tm/s7Nxun2/Jt685Ne6Fqoio0TrdQwhQYoboASUQpRSlcKlaWvjBMcu2UbJscAFtZBEOQQlIIEqDlEEFPUQtcABFYQCJ6tCnFGlioIUlOTQSuYAeuu1nYo/t4qR5d0335v5ZuYbaakDwQYHYtAJpyAP5+ACwFsAHwKsArCmAJUF2gv8qoloa3yaDHxnM+Js/Y8MfHMRnJUMqXhpM0Iqvle2ScdrRefjQTLw0jI42/2k443AoeLteSADv/0UqsHzm5Gq/4tVIAX/GCMV18s2KbgwSQbefh+c3/pJIgV/yMcftjfGOzcL7t3TI3OX4SIo11f3LIJ89/QKyD8fXgP97fHPhubGt+D66p5BDAqHDHwuH3DdtCd+rpvqSnWl3aR4T3qpZMr13HRyQ4aybN2SvzSIkcE1UuztQtwgjZSulE8HqZWoohukvTBVKhQ4kt6p49YSNK60kskN0jpN/Pp43CSDtK5kd9pnUd5CTXEivAoaKbg9K5Lj9ixr520UqehE+OTY1KuxY2NngrQaLvx+lHHuUHNFt8h8bvyV/PnYU4Uc10nFd3eGWSvfFxbzdLE0mQ38V3aGmc2bb4FF5hOlUuFsaaboM5XLfRL7P28nu6JHyDp2YiQ2ms1NZf18UCvi3HHWwTk1x5uIPEGvY3kJwv7KS8As3miLNXEKIBW/ufc8sxB4MCpcn2HP8iF6nPXR/kQHasz6VRf3DPxlCXh40PHeIpCTaEWd0RrUkorySe7xeT2AtSPwqNdS1QE/8Il2gW1/BwW5xUTfgNbakTdxIqzoGilHj6QcJRHfPRriKJjt9bLNzGob9sKkt7+hBmMJG1UmvyQJdlLF7nj9tPeZYjE7FTtSOjPtx0anC1mfHWIPVSd4ud4ViWCdyX1hcE932vc67lOAReIWmV5NB29fuFzMuqnW98ub2bUBbILlybyphotAL7OTpFwEKRyqOVHLJRQjJen61MsfobZEVIx8oiFvHa5C1ho0sECOXt97LVwvlme5GumVnWE6yU5USaOJlvtJw0h6lKdrMk/8Je+/UR4IlGIiFpj1vVJXVqhDkKpe8P7xgndH3oAt+ezrihRYT+YGqFwmKT6vmMIhXchl9oqnJHVn2laWhX03cDAX2I8D3h3ZUWMDia9k6T+x85na2wO1Q588cJ7Hgv/RjzKHQ0fmlPigLENwkH4aSCh4LTq467vjQi9kYAhG4EXIwzmYhVn1zwEAqIIKOw==)
- True BiS: [full raid](https://wowsims.com/forever/priest/dps/#eJzEVU9oHGUUnzd/37zJptPPJjv5EtvtIiWsJMzOZjUmQrZRa5RUQ2qp1UvTdtdN3OzWTENyrJ6k1ST0EEkUlOIhBLXSQ2jVg1SR6Gkp4lmKxSpEkhxaWA/KNzu7m+KfW+lj2Znv/b73fu+934OhDgQbHIhBJ5yAPJyBcwBvA3wEsALAmgJUFmgv8Csmoq3xaTLw3Y2Is/kQGfjLPDjLGVLxwkaEVHy/bJOOV4vOJ4Nk4IUlcLb6ScfrgUPFW/NABn73GVSD5zciVf+XK0AK/jVGKq6VbVJwYZIMvPUBOH/0k0QK/piPP2qvj3duFNw7J0fmLsF5UK6t7LoI8p2TyyD/enAV9HfGPx+aG9+Eayu7BjEoHDLwhbzPddOe+LluqivVlXaT4j3ppZIp13PTyXUZyrJ1U/7KIEYG10ixtwpxgzRSulI+7adWoopukPbSVKlQ4Eh6p46bi9C40komN0jrNPGbo3GTDNK6kt1pn0V5CzXFifAKaKTg1qxIjluzrJ23UaSiE+HTY1Ovx46MnQrSarjw52HGuUPNFd0i84Xx1/JnY88UclwnFd/bHmatfE9YzLPF0mQ28F/eHmY2b74JFplPlUqF06WZos9ULvdJ7GHeTnZFj5B15NhIbDSbm8r6+aBWxLmjrINzao43EXmCXsfyIoT9lReBWbzRFmviFEAqfnv3RWYh8GBUuDbDnudD9CTro72JDtSY9bsu7hn42yLw8KDj3YtATqIVdUarUEsqyie5x+f1ANaOwKNeS1UH/NAn2gG2/RsU5BYTfQtaa0fexImwomukHD6UcpREfOdoiKNgttfKNjOrbdgLk97ehhqMJWxUmfyKJNhJFbvj9dPu54rF7FTsUOnUtB8bnS5kfXaAPVKd4KV6VySCdSb3hcE93Wnf67hHARaJW2R6NR28PeFyMeuGWt8vb2bHBrAJlifzhhouAr3KjpNyHqRwqOZELZdQjJSk61Mvf4zaElEx8omGvHW4Clmr0MACOXp9741wvVie5Wqkl7eH6Tg7ViWNJlruJQ0j6XGersk88Y+8/0e5L1CKiVhg1g9KXVmhDkGqesH7zwvebXkdNuXTbypSYD2Z66BymaT4vGIKh3Qul9ktnpLUnWlbXhL2/cD+XGA/DXi3ZUeNDSS+lqUHYmcztbf7agc+ve88TwT/ox9nDoaOzAnxQVmC4CD9PJBQ8Gp0cMd3x4VeyMAQjMDLkIczMAuz6t8DAPyVCpk=)

</details>

> **Notes on the lists**
>
> - These lists were made for Shadow (optimized) (17/3/31), a build close to this page's Shadow — Raid (16/0/35): their stat values are within about 1% of each other, so the lists stand.
> - With about 50 haste rating or more (none of the lists below has any), the rotation without Mind Flay clipping is as good or better: +0.4% at 50, +0.5% at 100.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain; the flask alone is worth about 10%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +10.1% | 2 |
| Demonic Rune | restores mana (costs some health), once a pull | +2.8% | 20 |
| Elixir of Shadow Power | +40 shadow damage, 1 hour | +2.5% | 14 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.2% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +1.7% | 26 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.7% | 14 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.5% | 8 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.
- **Elixir of Shadow Power**: Alchemy 250. Maria Lumere in Stormwind sells the recipe, one at a time (Wowhead Forever, read 2026-12-11).
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Wizard Oil (main hand)**: Enchanting.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Major Spellblasting Potion | +47 spell damage, 30 sec, once a pull | +0.9% | 20 |
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.4% | 14 |

<details>
<summary>Where they come from</summary>

- **Major Spellblasting Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).
- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 20 × Demonic Rune
- [ ] 14 × Elixir of Shadow Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 14 × Elixir of the Mongoose
- [ ] 8 × Wizard Oil
- [ ] 20 × Major Spellblasting Potion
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
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: -0.1% / -0.1% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil needs the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Elixir of Shadow Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Elixir of Shadow Power, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Spellblasting Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Elixir of Shadow Power, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Shadow (optimized)](../research/raid/builds/opt-shadow-dps-raid-dps.md) (17/3/31, 914 DPS in a full raid) — [open the talent tree](https://talentsforever.com/priest/60/00520520003-3-50152001231302051-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

