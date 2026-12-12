# Demonology Warlock — Raid (group)

[Warlock](../README.md) > [Raid (group)](README.md) > Demonology

**✅ Recommended** for raid (the best warlock spec here, or within 3% of it).

**[Demonology — Raid](../research/raid/builds/demonology-ml-raid.md)** (2/31/18) — [open the talent tree](https://talentsforever.com/warlock/60/011-0025003031220301351-0550005003-12)

**Points with no effect on a boss:** **Demonic Embrace** (2) is a tier point for **Improved Sayaad**; **Master Summoner** (2) is a tier point for **Decimation**.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Setup, before the pull:** **Summon Imp** and **Demonic Sacrifice** it, then **Summon Succubus** and keep it out all fight: **Demonic Pact** keeps the sacrifice's buff while it is out. Keep **Demon Armor** on you.

**Before the pull:** **Shadow Bolt**, **Corruption**.

**Talents with no line below:** **Demonic Sacrifice**: before the pull, summon your Imp and sacrifice it (+15% Shadow damage: Forever swapped Classic's aspects, so the Imp, not the Succubus, is the Shadow sacrifice), then summon your Succubus: Demonic Pact keeps the Imp's buff while another demon is out; **Soul Link**: turn it on with your demon out (it lasts while the demon lives).

**Then press the first one that is ready**, top to bottom:

1. **Bane of Doom** (timing: see below)
2. **Searing Pain** (timing: see below)
3. **Bane of Agony**: keep it on the target, when Bane of Doom is not on the target
4. **Corruption** and **Immolate**: keep them on the target
5. **Life Tap** when your mana is below 50%, until the last 60 seconds of the fight
6. **Shadow Bolt**

**Shadow Bolt** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Death Coil**: at the very end of the fight, when another **Searing Pain** would no longer land in time
- **Searing Pain**: at the very end of the fight, when another **Shadow Bolt** would no longer land in time
- **Curse of the Elements**: first thing in the fight, once: it lasts 5 minutes (the simulated raid leaves this curse to you)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Before the pull you sacrifice the Imp with **Demonic Sacrifice**, then fight with the Succubus out and **Soul Link** on; **Demonic Pact** keeps the sacrifice while she is out. In the fight you keep **Curse of the Elements** on the boss, cast **Bane of Doom** every minute while more than a minute is left, keep **Corruption** and **Immolate** up and **Demonic Brand** up with **Searing Pain**, and cast **Shadow Bolt** the rest of the time. This is the official simulator's own Demo (Shadow Brand) rotation, played since 2026-11-19 (+8.1% over the rotation it replaced on this build in a full raid), with two changes from our rotation search of 2026-11-20: **Death Coil** at the top of the full list (it fires only in the fight's last moments) and **Life Tap** below 50% mana instead of 30% (+0.2% for this build on a third seed). In a 3-minute raid fight: **Shadow Bolt** 41 casts, **Searing Pain** 20, **Life Tap** 11, **Immolate** 10, **Corruption** 9, **Bane of Agony** 2, **Bane of Doom** 2, and the Succubus' Lash of Pain 15; **Shadow Bolt** 43% of the damage, **Corruption** 11%, **Bane of Doom** 11%, **Demonic Brand**'s hits 9%, **Immolate** 8%, **Searing Pain** 8%, the Succubus' melee 7%, **Bane of Agony** 3%.

**Why it works**

- Before the pull: **Summon Imp**, **Demonic Sacrifice** (+15% Shadow damage for 2 hours: Forever's Imp is the Shadow sacrifice), then **Summon Succubus** (6 seconds with 2 points in **Master Summoner**) and **Soul Link**. Open with a **Shadow Bolt** timed to land as the fight starts and **Corruption** right at the pull.
- The Succubus earns her place: while she is out, **Master Demonologist** gives you and her 10% more Shadow damage, **Soul Link** 3% more damage and **Demonic Knowledge** 60 more spell damage (100% of your level). In the official simulator her attack power (17% of your spell damage) and spell damage (10%) follow yours all fight; her melee is 7% of your damage and her Lash of Pain 2%.
- **Curse of the Elements** goes up first, about once a fight: 5 minutes of 10% more magic damage taken. The simulator turns the raid's own copy off and leaves it to you. As a Curse it sits beside your Bane.
- **Bane of Doom** next, whenever it is ready and more than a minute of the fight is left: it deals its damage after exactly one minute, 11% of yours from two casts. It holds the Bane slot, so **Bane of Agony** goes on only while no Doom is on the boss and more than 24 seconds are left: in a 3-minute fight, after the second Doom lands.
- **Searing Pain** ("Searing Pain for Brand") whenever **Demonic Brand** is off the boss or has under 2.5 seconds left: each cast brands the boss for 10 seconds, and the Succubus' next 6 attacks there deal extra Shadow damage. That is why the list casts it 20 times a fight: **Searing Pain** is 8% of your damage and the brand's hits another 9%.
- **Corruption** (a 1.6-second cast with this build's one point in **Improved Corruption**) and **Immolate** go back up once they are off the boss, unless the fight ends before they would run out: no **Corruption** in the last 18 seconds, no **Immolate** in the last 15, no **Bane of Agony** in the last 24.
- **Shadow Bolt** is the filler because nearly everything you stacked is Shadow: the sacrificed Imp's 15%, **Master Demonologist**'s 10% and **Improved Shadow Bolt**'s 20% for 12 seconds after your own crits, and **Ruin** makes those crits deal double damage. **Bane** cuts its cast to 2.5 seconds, **Agonizing Flames** adds 10% to it (and to **Immolate** and **Searing Pain**), and **Decimation** 6% once the boss is below 35% health.
- **Life Tap** (a global cooldown with no damage) below 50% mana while more than a minute is left, and in the last minute only when nothing else can be cast: 11 taps a fight. The list saves Talisman of Ephemeral Power for the last 15 seconds of a **Bane of Doom** (or a stretch with none up), and in a Doom's last 15 seconds it casts **Shadow Bolt** ahead of tapping.
- At the very end: **Searing Pain** when a **Shadow Bolt** would no longer land, and **Death Coil** (instant) in the last 1.5 seconds, when not even a **Searing Pain** would finish.

**Caveats**

- If the Succubus dies, summon her again (6 seconds and a Soul Shard) unless the boss is about to die, and turn **Soul Link** back on: without her you lose **Master Demonologist**, **Soul Link**, **Demonic Knowledge**, **Demonic Brand**'s hits and her own damage. Never summon the Imp in the fight: that cancels your sacrifice even with **Demonic Pact**.
- Threat: **Searing Pain** causes a high amount of threat. **Demonic Brand** halves it, but the brand's Shadow hits carry high threat of their own.
- Moving: **Bane of Doom**, **Bane of Agony**, **Curse of the Elements**, **Death Coil** and **Life Tap** are instant; **Corruption** keeps a 1.6-second cast in this build.
- Several targets (the simulated fights are one boss): with two or more, the list spreads **Bane of Agony** (on up to four targets), **Corruption** and **Immolate** over them, changing target to place them; with three or more it moves you within 5 yards and, once three stand that close, channels **Hellfire**, which burns you as well.
- The official list also has a **Shadow Bolt** line for the Enchant Weapon - Revelation: its buff makes your next spell a critical strike, and the list spends it on a **Shadow Bolt** when Shadow Vulnerability, your **Improved Shadow Bolt** debuff, is off the boss or about to run out. The short list above leaves that line out; it fires only when your weapon carries Revelation (the gear tables below give each list's weapon enchant). The list's other cooldown lines (a Major Spellblasting Potion, the racials Eureka!, Blood Fury and Berserking) do not apply either: the simulated warlock is a gnome with racials off and drinks Major Mana Potions.
- Ranks: the list casts **Corruption** at rank 6, **Immolate** at rank 7 and **Shadow Bolt** at rank 9, the trainer's top ranks: the class books' ranks above them are not in Forever on the evidence there is (2026-11-20; the raids opened on 2026-12-09, after these numbers; their loot is still to be checked for class books).
- The list never casts **Soul Fire**, so **Decimation**'s Soul Fire half does nothing here; **Demonic Embrace** and **Master Summoner** only count toward the points the tree needs (the simulator finds no change without them).

**When to change it**

- In the last minute start no **Bane of Doom**: it would not land. In the last 24 seconds start no **Bane of Agony**, in the last 18 no **Corruption** and in the last 15 no **Immolate**: cast **Shadow Bolt**, then **Searing Pain** and **Death Coil** at the very end.
- A boss needs only one **Curse of the Elements** (in Classic two never stacked): if another warlock keeps it up, take the curse your raid gives you, such as **Curse of Recklessness** for the physical fighters.
- If your threat nears the tank's, stop the brand's **Searing Pain** casts first: the tooltips give them and the brand's Shadow hits high threat.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Affliction | 2 | Suppression 1, Improved Corruption 1 |
| Demonology | 31 | Demonic Embrace 2 (tier point: needed to reach Improved Sayaad), Unholy Power 5, Fel Vitality 3, Improved Sayaad 3, Demonic Sacrifice 1, Master Summoner 2 (tier point: needed to reach Decimation), Decimation 2, Demonic Brand 3, Soul Link 1, Demonic Knowledge 3, Master Demonologist 5, Demonic Pact 1 |
| Destruction | 18 | Improved Shadow Bolt 5, Bane 5, Ruin 5, Agonizing Flames 3 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** a full search on 2026-10-03 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 983 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 864 | - |
| True Pre-BiS | 983 | +13.8% over Easy Pre-BiS |
| True BiS | 988 | +14.4% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.4.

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
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | [Bad Mojo Mask](https://www.wowhead.com/forever/item=9470), about 1.9% less<br>dungeon, Shadowpriest Sezz'ziz, Zul'Farrak | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about the same as the 2nd<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.2% less<br>Baron Rivendare, Stratholme, about 20% a run | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about the same as the 2nd<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.0% less<br>Immol'thar, Dire Maul, about 17% a run | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388), about 1.5% less<br>Postmaster Malown, Stratholme, about 23% a run | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.3% less<br>quest: Winterfall Activity | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about the same as the 2nd<br>dungeon, Dark Coffer, Blackrock Depths | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about 0.7% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.6% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.4% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.4% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.8% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same as the 2nd<br>quest: Trolls of a Feather | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same as the 2nd<br>quest: Trolls of a Feather | - |
| Main hand | [Blade of the New Moon](https://www.wowhead.com/forever/item=18372), about 0.9% less<br>Immol'thar, Dire Maul, about 18% a run | [Mind Carver](https://www.wowhead.com/forever/item=18396), about the same as the 2nd<br>dungeon, Prince Tortheldrin, Dire Maul | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.2% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.1% less<br>dungeon, Baron Rivendare, Stratholme | [Felflick's Fire Flicker](https://www.wowhead.com/forever/item=275837), about the same as the 2nd<br>quest: A Revenge Now Bitter | - |

*Hit: spells 4.8% (cap 17%).*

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
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) | Darkmaster Gandling, Scholomance, about 13% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | [Bad Mojo Mask](https://www.wowhead.com/forever/item=9470), about 1.9% less<br>dungeon, Shadowpriest Sezz'ziz, Zul'Farrak | - |
| Neck | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about 0.4% less<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about the same as the 2nd<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about 0.2% less<br>Baron Rivendare, Stratholme, about 20% a run | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about the same as the 2nd<br>Ramstein the Gorger, Stratholme, about 11% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Shroud of the Exile](https://www.wowhead.com/forever/item=15421), about the same as the 2nd<br>quest: In Dreams | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 1.0% less<br>Immol'thar, Dire Maul, about 17% a run | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388), about 1.5% less<br>Postmaster Malown, Stratholme, about 23% a run | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.3% less<br>quest: Winterfall Activity | [Mana Shaping Handwraps](https://www.wowhead.com/forever/item=22256), about the same as the 2nd<br>dungeon, Dark Coffer, Blackrock Depths | - |
| Waist | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about 0.7% less<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 0.6% less<br>dungeon, The Beast, Blackrock Spire | [Magister's Leggings](https://www.wowhead.com/forever/item=16687), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 11% a run | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same as the 2nd<br>War Master Voone, Blackrock Spire, about 15% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.4% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about 0.4% less<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.8% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same as the 2nd<br>quest: Trolls of a Feather | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 0.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same as the 2nd<br>quest: Trolls of a Feather | - |
| Main hand | [Blade of the New Moon](https://www.wowhead.com/forever/item=18372), about 0.9% less<br>Immol'thar, Dire Maul, about 18% a run | [Mind Carver](https://www.wowhead.com/forever/item=18396), about the same as the 2nd<br>dungeon, Prince Tortheldrin, Dire Maul | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about 0.2% less<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.1% less<br>dungeon, Baron Rivendare, Stratholme | [Felflick's Fire Flicker](https://www.wowhead.com/forever/item=275837), about the same as the 2nd<br>quest: A Revenge Now Bitter | - |

*Hit: spells 4.8% (cap 17%).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.7.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Deathmist Mask](https://www.wowhead.com/forever/item=226909), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 0.6% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 1.2% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 1.1% less<br>crafted, Tailoring | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Deathmist Wraps](https://www.wowhead.com/forever/item=226911), about 0.3% less<br>Tier 0.5 chain, sold by Deliana | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.9% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.7% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Staff of Sorrow](https://www.wowhead.com/forever/item=280082), about the same as the 2nd<br>world drop: the auction house, rarely listed | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396), about 0.1% less<br>Skul, Stratholme, about 29% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 7% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Deathmist Mask](https://www.wowhead.com/forever/item=226909), about 0.5% less<br>Tier 0.5 chain, sold by Mokvar | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 0.6% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 1.2% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 1.1% less<br>crafted, Tailoring | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Deathmist Wraps](https://www.wowhead.com/forever/item=226911), about 0.3% less<br>Tier 0.5 chain, sold by Mokvar | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.9% less<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910), about 0.1% less<br>Tier 0.5 chain, sold by Mokvar | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231), about the same<br>War Master Voone, Blackrock Spire, about 15% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.1% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.7% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Staff of Sorrow](https://www.wowhead.com/forever/item=280082), about the same as the 2nd<br>world drop: the auction house, rarely listed | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396), about 0.1% less<br>Skul, Stratholme, about 29% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 6% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.2% less<br>dungeon, Magistrate Barthilas, Stratholme | [Red Mageweave Headband](https://www.wowhead.com/forever/item=10033), about 1.5% less<br>crafted, Tailoring | - |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about 0.3% less<br>quest: 1200 Tickets - Orb of the Darkmoon | [Star of Mystaria](https://www.wowhead.com/forever/item=12103), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 0.6% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about 1.2% less<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about the same as the 2nd<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.2% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 1.1% less<br>crafted, Tailoring | - |
| Wrist | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 0.9% less<br>crafted, Tailoring | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about the same as the 2nd<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.6% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about 1.2% less<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.2% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Leggings of Torment](https://www.wowhead.com/forever/item=22342), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd<br>crafted, Tailoring | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.3% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same as the 2nd<br>auction house | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.7% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Staff of Sorrow](https://www.wowhead.com/forever/item=280082), about the same as the 2nd<br>world drop: the auction house, rarely listed | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | not raced | not raced | Essence of Air, Essence of Water |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396), about 0.1% less<br>Skul, Stratholme, about 29% a run | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about the same as the 2nd<br>Death Knight Darkreaver, Scholomance, about 25% a run | - |

*Hit: spells 9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.8.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

This set differs from True Pre-BiS outside the raid slots, in Feet (Kayser's Boots of Precision): the True BiS make chose it with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Deathmist Mask](https://www.wowhead.com/forever/item=226909), about 0.5% less<br>Tier 0.5 chain, sold by Deliana | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.2% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.5% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.9% less<br>crafted, Tailoring | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Deathmist Wraps](https://www.wowhead.com/forever/item=226911), about 0.2% less<br>Tier 0.5 chain, sold by Deliana | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.5% less<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.5% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335), about 1.9% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 8.9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

This set differs from True Pre-BiS outside the raid slots, in Legs (Deathmist Leggings), Feet (Kayser's Boots of Precision): the True BiS make chose them with its raid items in the set.

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Mokvar | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Deathmist Mask](https://www.wowhead.com/forever/item=226909), about 0.5% less<br>Tier 0.5 chain, sold by Mokvar | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: For All To See | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.2% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.5% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.9% less<br>crafted, Tailoring | - |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.7% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Deathmist Wraps](https://www.wowhead.com/forever/item=226911), about 0.2% less<br>Tier 0.5 chain, sold by Mokvar | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.5% less<br>crafted, Tailoring | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about the same<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about the same as the 2nd<br>Highlord Omokk, Blackrock Spire, about 15% a run | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.3% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about 0.2% less<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: For All To See | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.5% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335), about 1.9% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 8.9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Deathmist Leggings](https://www.wowhead.com/forever/item=226910) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Revelation](https://www.wowhead.com/forever/spell=1248806) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 1.1% less<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about 1.6% less<br>crafted, Tailoring | - |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 0.1% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426), about the same as the 2nd<br>quest: 1200 Tickets - Orb of the Darkmoon | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.6% less<br>crafted, Tailoring | [Burial Shawl](https://www.wowhead.com/forever/item=18681), about 1.2% less<br>Lord Alexei Barov, Scholomance, about 2.7% a run; Doctor Theolen Krastinov (1.8%) and Instructor Malicia (1.1%) drop it too | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269), about 0.7% less<br>crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 1.2% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057), about 0.5% less<br>Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.9% less<br>crafted, Tailoring | - |
| Wrist | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about 0.8% less<br>crafted, Tailoring | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407), about 0.5% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about the same as the 2nd<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 0.5% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about 1.3% less<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.1% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Leggings of Torment](https://www.wowhead.com/forever/item=22342), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about the same as the 2nd<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about 0.4% less<br>Darkmaster Gandling, Scholomance, about 11% a run | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | - |
| Finger | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403), about 0.3% less<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.5% less<br>quest: Harnessing Shadows | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about the same as the 2nd<br>Jed Runewatcher, Blackrock Spire, about 37% a run | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467), about 0.2% less<br>quest: Harnessing Shadows | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.5% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335), about 1.9% less<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Cerulean Dye x4, Sulfuric Acid x4 |
| Off hand | not raced | not raced | Essence of Air, Essence of Water |
| Ranged/relic | [Oblivion's Touch](https://www.wowhead.com/forever/item=18761), about 0.1% less<br>Death Knight Darkreaver, Scholomance, about 25% a run | [Brilliant Wand](https://www.wowhead.com/forever/item=249385) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Hit: spells 9.9% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*
*3 of the 11 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good. 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#eJzEV11sHFcVnnNndvbusWOvT4wzuWnk8bRNnEl2MzvuunGs4I2TUucHCCRCiC3QjXdtb7resXY3JOGFQCKEWtOgxqpiN1Kjtg9pIKX4oYIgIVKESP0U8cBDg1BlFFFVAhU/9MF9QfOz9rrrdQy06n2w75y595vvu/OdOWfxIQ5R0ECHbngaxmACzgP8BOAawHUAavbuMvfuHhDTgsvRiDiNYf7xTdA+3IhhfuGXoM2kUOEfTAEq/KW7UVT5O0XtF4MY5s9Ng/bvflT5215A4fcvAYb5vV95m1X+xlN++MW7UVT4H94AlPnPxlHhb92NYpjfvwrav/pRQpkvFAwreiff/c+C9dHJY8+/As8Cu5h/AdhHJ2eA/WP/DYhM5u+/2vrm0PP5N+HVU+/Bxfwg99hDCm4xw0okYpZlJy2rx+pJ2LbVYyV6komYlUxaluWG7zD5LmuaZ5c1TGJYhFDmP00b5izbzmXaPMs6OBCfYX5c8BtLM1RRiVnxPmxBeQEkI4whlGOJMrYHMFfSRgTDGIpZ8USZOsVW3Gi28RBFZpiKCr8wCYIdloQ7//EkkCLYXom2iUfmoQs7jx8qjhZyu798ulDJ6ycypdFcRT9wulTO6Ued0fwwPSmewMcpiVGzhaskz4PkPhOhB9tN4iEKz6kKsmjIjyaxyeXytuLFbkDE5YqQjAJtF4+iZnbwELlkWhbVJowcdJxxvZIffkZEUOb3FGJRRjvFDtyyqGrYcTyXKeWLo/qxTL6ojzglfbCUKWYF+qK8xZaIe9SghlpiHjbjpuN5V1hV0kHnRCBot4h5O0Ird2jYseIMljd8X5zFMTGC/dSH28xH3Le1qHZg+/5x53SxojsjuiujrBdyI5UADluNDdhkL4tCV/2KQMeiuhHb8kU9eU4vZYqjOReo58Q8NGHkgOMUss6ZYpmugpgGvAQ0Cdi5qD6E4tD4RMn5Xi6rHx/LZJ0z+qBTqOhHis6ZIkbmFPcdn//7MWyaBe5PNcADYj+2vqs2o8J/9BwQi4Y0wLi5i8u04Rbgclg0tiE2G4h8AYK4/4+6RGcjIe5J8NfS3nE/bHbx0Foer9rzwiTQS0AjmYnCd52Jim5bdm8skYjZ1l59eMw9pazulPRMNpvL6ifP6ZWxnF5yKplK3inq5VymNDymd5dzOT2bG3eKTsEZPRcrZfLZWHVRzF8UP1V2ijtEArtpG7aZrVwmdlISXmYlrUe9kO9TL9RrlT05r6cpIqqpuzR9Pa3JZvHBmbRVbMEOasewEUL5XVnCiJvKz3LGlQ9Aol3CRIN0/5a/hkv1Tj3sZlbE/Jva0K994nGM0y4/E+2Q58Gai9tpD1SuAU16Om6n6Wviq/gkPYEJ2o3tgpZ3LOF4xP7MJWwRzT5VX0E9pk+UDoshHKB9NQSupJHMaPAd4C+Eg5gwtDW9dCVNr4B4GfBFoMuA36YqqyuBOW+pwdUgperoxcWuBoraDaonjzZZ/y3LhoKnVhE89WDBU2n6OYjrgC8DXQUcoewyXo3gqTQeoUP/t+Cls1xV+dR6lM+B+BPg74B+CwEdvkTHNb/nm9WfflAM1rzAXuOx/+UF1KJMrYGyDjHMfAsal5B+0YcWxdfIsLpn3k5Xc8x14sPU9cCEqJq+fv3qfgo8Y/5RqS0gR8VhTIkv4k7agcLUuExNp5arkP/FSyTLK2vTJ6uX2zpEL16GdaH1WOtB+831VjoiDuGA2IcmdeNmc9Mn0VRUkO1ZBxi/uXD00xPK/3oNPkW0uWtAQ+JLuI/6149U19FUa05ejOJ36Cl0q2ojNNsu11HBHbTdM41M7FuS31PavZbVuNLZX6hpzyhw2T3F3rt640PGLOvkCrXNshbOKCjoyJLlqkPvKfbOtdoX2jCn1PQi9jOr5CZ9g0406ESVuk50RTSyapQHUfsHjZpNytEw9orHcKPRhq2z4DZR5z/+invaGuBWc8tyExWEg8ONJ8u4wWjCyAIEnc1aH5332R34kGV/KEve6EvNsGZE5FzWWQqGdOOSHHFvSOdHUm3uf0mKpzbPTLvjnYGuEW/8ZcB+n2mKPmD+nkmfy6ikqrPPdGy7+Zk/p8/7+/XXUvuDQOpp93frNHgX0nsDpsx/vWmw5uetBXsgBUNwDL4JYzABZ+Gs8p8BANRegEk=)
- True BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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)

</details>

**Changed in the game since this page's data:**

- Blizzard's hotfixes cut pets' auto attack damage (20% on 2026-12-08, 17% since 2026-12-09). Demons take the cut in the game (the official simulator's count of combat logs, 2026-12-10: a Sayaad's median hit 0.80 of before), and this page's numbers include it since 2026-12-10: this build reads 1.1% lower than without it.

> **Notes on the lists**
>
> - Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet.
> - Easy Pre-BiS: Waist: Highlander's Cloth Girdle (PvP), or Clutch of Andros without PvP, about 0.6% less.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The nine core items give most of the gain; the flask alone is worth about 14%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-11 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +13.5% | 2 |
| Major Mana Potion | restores mana, once a pull | +3.0% | 20 |
| Major Spellstone (main hand) | +21 shadow damage on your weapon; your own stone | +2.9% | 8 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +2.9% | 14 |
| Elixir of Shadow Power | +40 shadow damage, 1 hour | +2.7% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.3% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +1.9% | 8 |
| Demonic Rune | restores mana (costs some health), once a pull | +1.9% | 20 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.9% | 14 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Major Mana Potion**: Alchemy.
- **Major Spellstone (main hand)**: Conjure it before the raid.
  Forever lets a stone or oil and a poison, firestone or scroll sit on one weapon together (the official simulator models both), so this hand carries both.
- **Greater Arcane Elixir**: Alchemy.
- **Elixir of Shadow Power**: Alchemy 250. Maria Lumere in Stormwind sells the recipe, one at a time (Wowhead Forever, read 2026-12-11).
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.8% | 14 |
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | +0.5% | 14 |

<details>
<summary>Where they come from</summary>

- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 20 × Major Mana Potion
- [ ] Major Spellstone (conjure it before the raid)
- [ ] 14 × Greater Arcane Elixir
- [ ] 14 × Elixir of Shadow Power
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 20 × Demonic Rune
- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Cerebral Cortex Compound (turn-in)
- [ ] 14 × Greater Mageblood Elixir

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-11: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: about 0 / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Shadow Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Mageblood Elixir, 1 Elixir of Shadow Power, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Mana Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Shadow Power, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Demonology — Demonic Pact](../research/raid/builds/demonology-pact-raid.md) (2/31/18, 976 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warlock/60/101-0035003021220301351-0550005003-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

