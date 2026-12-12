# Affliction Warlock — Raid (group)

[Warlock](../README.md) > [Raid (group)](README.md) > Affliction

**✅ Recommended** for raid (the best warlock spec here, or within 3% of it).

**[Affliction — Wrack](../research/raid/builds/affliction-wrack-raid.md)** (35/11/5) — [open the talent tree](https://talentsforever.com/warlock/60/25500020135201351-0050203001-05-12)

**Points with no effect on a boss:** **Demonic Aegis** (2) is a tier point for **Demonic Sacrifice**; **Demonic Embrace** (5) is a tier point for **Demonic Aegis**.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Setup, before the pull:** **Summon Imp**, then **Demonic Sacrifice** it: you fight with its buff and no demon, which the rotation below assumes. Keep **Demon Armor** on you.

**Before the pull:** **Shadow Bolt**.

**Talents with no line below:** **Demonic Sacrifice**: before the pull, summon your Imp and sacrifice it (+15% Shadow damage: Forever swapped Classic's aspects, so the Imp, not the Succubus, is the Shadow sacrifice for 2 hours; summoning any demon cancels it).

**Then press the first one that is ready**, top to bottom:

1. **Amplify Curse** when Bane of Agony is not on the target, until the last 12 seconds of the fight; no global cooldown, so press it alongside the others
2. **Bane of Agony**: keep it on the target, until the last 12 seconds of the fight
3. **Corruption**: keep it on the target
4. **Siphon Life**: keep it on the target, when Shadow Vulnerability is not on the target
5. **Shadow Bolt** when Shadow Trance is active
6. **Life Tap** when your mana is below 30%, until the last 60 seconds of the fight
7. **Wrack**; stop it when 2 ticks of it have landed and Corruption is not on the target or 2 ticks of it have landed and Bane of Agony is not on the target and Bane of Doom is not on the target

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Death Coil**: at the very end of the fight, when another **Shadow Bolt** would no longer land in time
- **Curse of the Elements**: first thing in the fight, once: it lasts 5 minutes (the simulated raid leaves this curse to you)

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

You fight without a demon: before the pull you sacrifice the Imp with **Demonic Sacrifice**. In the fight you keep **Curse of the Elements**, **Bane of Agony**, **Corruption** and **Siphon Life** on the boss and channel **Wrack** whenever none of them needs putting back: while you channel it, your three damage-over-time spells tick twice as fast. This is the official simulator's own Aff (Wrack) rotation, played with its own build and options since 2026-11-19, with two changes from our rotation search of 2026-11-20: the curse and the dots come before the trinkets and potions, and Weakness Analyzer is used whenever it is ready (together +0.6% for this build in a full raid on a third seed). In a 3-minute raid fight: **Wrack** 28 channels, **Corruption** 10 casts, **Shadow Bolt** 8, **Bane of Agony** 8, **Siphon Life** 5, and **Curse of the Elements**, **Amplify Curse** and **Death Coil** about once each; **Wrack** 37% of the damage, **Bane of Agony** 26%, **Corruption** 23%, **Siphon Life** 7%, **Shadow Bolt** 6%.

**Why it works**

- Before the pull: **Summon Imp**, then **Demonic Sacrifice**: +15% Shadow damage for 2 hours (Forever swapped Classic's aspects, so the Imp is the Shadow sacrifice). Summoning any demon ends it, so you play the fight without one. The 11 Demonology points are there for the sacrifice: of the points on the way only **Fel Vitality** (15% more mana) adds anything, and the simulator finds no change without **Demonic Embrace** or **Demonic Aegis**. Then start a **Shadow Bolt** so it lands as the fight begins.
- **Curse of the Elements** comes first, about once a fight: 5 minutes of 10% more magic damage taken, Shadow included (Curse of Shadow is gone in Forever). The simulator turns the raid's own copy of the curse off and leaves it to you. It is a Curse and **Bane of Agony** is a Bane, so both stay on the boss together.
- Then the dots, each only once it is off the boss: **Amplify Curse** and **Bane of Agony** while more than 12 seconds of the fight are left, **Corruption** while more than 9 are left, **Siphon Life** while more than its own 30 seconds are left. **Bane of Agony** starts weak and builds up over its 24 seconds, so it is never refreshed early; **Amplify Curse** (off the global cooldown, a 3-minute cooldown, so once a fight) makes it 50% stronger and **Improved Bane of Agony** adds 10%. **Corruption** is instant with 5 points in **Improved Corruption**.
- **Siphon Life** waits for the channel: the list never breaks a **Wrack** for it, and it holds it while Shadow Vulnerability, your **Improved Shadow Bolt** debuff, is on the boss.
- **Wrack** is the filler. While you channel it, your **Corruption**, **Bane of Agony** and **Siphon Life** on the boss deal their periodic damage 100% faster (in the simulator every extra tick is a full one and each dot still ends when it would have), and **Soul Siphon** (3 points) adds 12% to **Wrack** for each of those three dots on the boss, up to 36%. So the dots go up first and you channel the rest of the time: **Wrack**'s own hits are 37% of your damage, and the three dots, which tick twice as fast under it, another 56%. A channel costs 200 mana for 6 seconds.
- A channel ends early, after at least 2 ticks, when **Corruption** has fallen off the boss, or **Bane of Agony** has (with no **Bane of Doom** up): you put the dot back and channel again.
- In the fight, **Shadow Bolt** only with a Shadow Trance: **Nightfall** (2 points) gives each **Corruption** and **Wrack** tick a 4% chance to make your next **Shadow Bolt** instant, and the list casts it before the next channel. Its crits put **Improved Shadow Bolt**'s 20% more Shadow damage from you on the boss for 12 seconds, **Wrack** and the dots included; **Malevolence** adds 5% to your Shadow crit chance, **Shadow Mastery** 10% to your Shadow damage, and **Pandemic** doubles the crit bonus of **Wrack** and your dots.
- **Life Tap** only below 1,800 mana or 30% with more than a minute left, or when you cannot pay for anything else: 0.06 taps a fight in a full raid, so **Improved Life Tap**'s 2 points change nothing there. **Death Coil** (instant) goes in at the end, when a **Shadow Bolt** started then would land too late.
- The simulated gear holds two on-use trinkets: Talisman of Ephemeral Power goes with the other cooldowns (twice a fight) and Weakness Analyzer whenever it is ready (once).

**Caveats**

- No demon: summoning any demon ends **Demonic Sacrifice**'s 15%. If you die, summon the Imp and sacrifice it again before the next pull.
- Moving: **Wrack** is a channel and moving ends it. Your dots, **Curse of the Elements**, **Amplify Curse**, **Death Coil**, **Life Tap** and a Shadow Trance **Shadow Bolt** are instant: use them on the move, and channel again as soon as you stand still, since the dots tick faster only while you channel.
- The simulator's authors measured in game how the faster ticks start when you begin a **Wrack** (their evidence note EV-0085); what happens at the instant a channel ends is their assumption, not yet measured.
- Several targets (the simulated fights are one boss): with two or more the list puts **Bane of Doom** on your target while more than a minute is left, spreads **Bane of Agony** (on up to four targets, the first with **Amplify Curse**) and **Corruption** over the others, changing target to place them, and casts no **Siphon Life**.
- Ranks: the list casts **Corruption** at rank 6 and **Shadow Bolt** at rank 9, the trainer's top ranks: the books for **Corruption** rank 7 and **Shadow Bolt** rank 10 are not in Forever on the evidence there is (2026-11-20; the raids opened on 2026-12-09, after these numbers; their loot is still to be checked for class books).
- The official list also times Frozen Heart of the Mountain, a Major Spellblasting Potion and the racials Eureka! and Blood Fury to your dots (its **Siphon Life** line also waits while Blood Fury, the orc racial, is up). The simulated setup has none of them (a gnome with racials off, Major Mana Potions), so the list above leaves those conditions out.
- The 30/0/21 builds under "Builds that play as a hybrid" play another list, SM/Ruin, which leads with **Bane of Doom** and fills with **Shadow Bolt**: see the Shadow Bolt hybrid page.

**When to change it**

- Near the end: the list starts no **Bane of Agony** in the last 12 seconds, no **Corruption** in the last 9 and no **Siphon Life** in the last 30. Keep channelling **Wrack**, and use **Death Coil** when a **Shadow Bolt** would no longer land.
- A boss needs only one **Curse of the Elements** (in Classic two never stacked): if another warlock keeps it up, take the curse your raid gives you, such as **Curse of Recklessness** for the physical fighters or **Curse of Tongues** on a caster boss.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Affliction | 35 | Improved Life Tap 2, Suppression 5, Improved Corruption 5, Improved Bane of Agony 2, Amplify Curse 1, Pandemic 3, Malevolence 5, Nightfall 2, Siphon Life 1, Soul Siphon 3, Shadow Mastery 5, Wrack 1 |
| Demonology | 11 | Demonic Embrace 5 (tier point: needed to reach Demonic Aegis), Demonic Aegis 2 (tier point: needed to reach Demonic Sacrifice), Fel Vitality 3, Demonic Sacrifice 1 |
| Destruction | 5 | Improved Shadow Bolt 5 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 987 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 850 | - |
| True Pre-BiS | 987 | +16.1% over Easy Pre-BiS |
| True BiS | 992 | +16.7% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.5.

<details>
<summary>The Easy Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Deadwalker Mantle](https://www.wowhead.com/forever/item=14538) | Rattlegore, Scholomance, about 14% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) | quest: The Princess's Surprise | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: General Drakkisath's Demise | - |
| Main hand | [Blade of the New Moon](https://www.wowhead.com/forever/item=18372) | Immol'thar, Dire Maul, about 18% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Bad Mojo Mask](https://www.wowhead.com/forever/item=9470), about 1.6% less<br>dungeon, Shadowpriest Sezz'ziz, Zul'Farrak | - |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about the same<br>quest: Falrin's Vendetta | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about the same as the 2nd<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Stormpike Sage's Cloak](https://www.wowhead.com/forever/item=19086) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 0.1% less<br>Immol'thar, Dire Maul, about 17% a run | [Robes of Servitude](https://www.wowhead.com/forever/item=20530), about 0.6% less<br>quest: Trolls of a Feather | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.3% less<br>quest: Winterfall Activity | [Gloves of Shadowy Mist](https://www.wowhead.com/forever/item=18306), about 0.6% less<br>dungeon, Zevrim Thornhoof, Dire Maul | - |
| Waist | [Stormpike Cloth Girdle](https://www.wowhead.com/forever/item=19094) **PvP**, about 0.4% less<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith | [Valconian Sash](https://www.wowhead.com/forever/item=12083), about 0.7% less<br>quest: A Taste of Flame | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 1.0% less<br>dungeon, The Beast, Blackrock Spire | [Incanter's Pantaloons](https://www.wowhead.com/forever/item=270127), about 1.5% less<br>quest: Pusillin and the Elder Azj'Tordin | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Maleki's Footwraps](https://www.wowhead.com/forever/item=18735), about the same as the 2nd<br>dungeon, Maleki the Pallid, Stratholme | - |
| Finger | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about 0.6% less<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Lorekeeper's Ring](https://www.wowhead.com/forever/item=19522) **PvP**, about 0.5% less<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 0.6% less<br>quest: Trolls of a Feather | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 1.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same<br>quest: Trolls of a Feather | [Second Wind](https://www.wowhead.com/forever/item=11819), about 0.8% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 1.6% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Witchblade](https://www.wowhead.com/forever/item=13964), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 13% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about the same<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.1% less<br>dungeon, Baron Rivendare, Stratholme | [Lethtendris's Wand](https://www.wowhead.com/forever/item=18301), about the same as the 2nd<br>dungeon, Lethtendris, Dire Maul | - |

*Hit: spells 8.8% (cap 17%).*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) | Cannon Master Willey, Stratholme, about 20% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Deadwalker Mantle](https://www.wowhead.com/forever/item=14538) | Rattlegore, Scholomance, about 14% a run | - |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) | Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) | Impaan the Imprisoner, Blackmaw Hold, about 33% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) | Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) | Highlord Omokk, Blackrock Spire, about 15% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) | quest: The Princess Saved? | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | quest: For The Horde! | - |
| Main hand | [Blade of the New Moon](https://www.wowhead.com/forever/item=18372) | Immol'thar, Dire Maul, about 18% a run | [Enchant Weapon - Insight](https://www.wowhead.com/forever/spell=1248758) |
| Off hand | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | Pusillin, Dire Maul, about 21% a run | [Enchant Off-Hand - Wisdom](https://www.wowhead.com/forever/spell=1219579) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) | Darkmaster Gandling, Scholomance, about 13% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Bad Mojo Mask](https://www.wowhead.com/forever/item=9470), about 1.6% less<br>dungeon, Shadowpriest Sezz'ziz, Zul'Farrak | - |
| Neck | [Beads of Ogre Mojo](https://www.wowhead.com/forever/item=22149), about the same<br>quest: Falrin's Vendetta | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about the same as the 2nd<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720), about the same<br>Grand Crusader Dathrohan, Stratholme, about 17% a run | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 20% a run | - |
| Back | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350), about the same<br>Magister Kalendris, Dire Maul, about 15% a run | [Frostwolf Advisor's Cloak](https://www.wowhead.com/forever/item=19085) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385), about 0.1% less<br>Immol'thar, Dire Maul, about 17% a run | [Robes of Servitude](https://www.wowhead.com/forever/item=20530), about 0.6% less<br>quest: Trolls of a Feather | - |
| Wrist | [Shallow Bindings](https://www.wowhead.com/forever/item=275390), about 0.3% less<br>quest: Water of Hyjal | [Spidertank Oilrag](https://www.wowhead.com/forever/item=9448), about the same as the 2nd<br>dungeon, Electrocutioner 6000, Gnomeregan | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Earth Warder's Gloves](https://www.wowhead.com/forever/item=21318), about 0.3% less<br>quest: Winterfall Activity | [Gloves of Shadowy Mist](https://www.wowhead.com/forever/item=18306), about 0.6% less<br>dungeon, Zevrim Thornhoof, Dire Maul | - |
| Waist | [Frostwolf Cloth Belt](https://www.wowhead.com/forever/item=19090) **PvP**, about 0.4% less<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | [Valconian Sash](https://www.wowhead.com/forever/item=12083), about 0.7% less<br>quest: A Taste of Flame | - |
| Legs | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965), about 1.0% less<br>dungeon, The Beast, Blackrock Spire | [Incanter's Pantaloons](https://www.wowhead.com/forever/item=270127), about 1.5% less<br>quest: Pusillin and the Elder Azj'Tordin | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Maleki's Footwraps](https://www.wowhead.com/forever/item=18735), about the same as the 2nd<br>dungeon, Maleki the Pallid, Stratholme | - |
| Finger | [Advisor's Ring](https://www.wowhead.com/forever/item=19518) **PvP**, about 0.6% less<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Finger | [Advisor's Ring](https://www.wowhead.com/forever/item=19518) **PvP**, about 0.5% less<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Blood of the Martyr](https://www.wowhead.com/forever/item=17045), about the same as the 2nd<br>quest: Aurius' Reckoning | - |
| Trinket | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 0.6% less<br>quest: Trolls of a Feather | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), about 1.3% less<br>Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about the same<br>quest: Trolls of a Feather | [Second Wind](https://www.wowhead.com/forever/item=11819), about 0.8% less<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Main hand | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 1.6% less<br>dungeon, Prince Tortheldrin, Dire Maul | [Witchblade](https://www.wowhead.com/forever/item=13964), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 13% a run | Pyrite x4, Frilled Lichen x4 |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904), about the same<br>quest: It's Dangerous to Go Alone | [Tome of the Lost](https://www.wowhead.com/forever/item=22253), about the same as the 2nd<br>General Drakkisath, Blackrock Spire, about 23% a run | Essence of Air, Essence of Water |
| Ranged/relic | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about 0.1% less<br>dungeon, Baron Rivendare, Stratholme | [Lethtendris's Wand](https://www.wowhead.com/forever/item=18301), about the same as the 2nd<br>dungeon, Lethtendris, Dire Maul | - |

*Hit: spells 8.8% (cap 17%).*

</details>

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.6.

<details>
<summary>The True Pre-BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** (Alliance; Horde: [its own copy](https://www.wowhead.com/forever/item=20220), the same name and stats) | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about the same as the 2nd<br>crafted, Tailoring | - |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691), about the same<br>Vectus, Scholomance, about 3.9% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.5% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.4% less<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.7% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | *without Tailoring:* [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.5% less<br>crafted, Tailoring | [Felcloth Robe](https://www.wowhead.com/forever/item=14106), about 1.0% less<br>crafted, Tailoring | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.8% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.2% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about 1.0% less<br>crafted, Tailoring | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.4% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about 0.1% less<br>crafted, Tailoring | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd<br>crafted, Tailoring | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.1% less<br>auction house | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.2% less<br>auction house | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.8% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 1.1% less<br>quest: Trolls of a Feather | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 0.5% less<br>quest: Trolls of a Feather | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.6% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 2.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 8% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** (Horde; Alliance: [its own copy](https://www.wowhead.com/forever/item=20069), the same name and stats) | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about the same as the 2nd<br>crafted, Tailoring | - |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691), about the same<br>Vectus, Scholomance, about 3.9% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.5% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.4% less<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.7% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | *without Tailoring:* [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.5% less<br>crafted, Tailoring | [Felcloth Robe](https://www.wowhead.com/forever/item=14106), about 1.0% less<br>crafted, Tailoring | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.8% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.2% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.7% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about 1.0% less<br>crafted, Tailoring | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.4% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about 0.1% less<br>crafted, Tailoring | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd<br>crafted, Tailoring | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.1% less<br>auction house | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.2% less<br>auction house | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.8% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.6% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 2.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 8% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) | crafted, Tailoring | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.7% less<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about the same as the 2nd<br>crafted, Tailoring | - |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691), about the same<br>Vectus, Scholomance, about 3.9% a run | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about 0.5% less<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.4% less<br>crafted, Tailoring | [Argent Shoulders](https://www.wowhead.com/forever/item=19059), about the same as the 2nd<br>crafted, Tailoring | - |
| Back | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.7% less<br>crafted, Leatherworking | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623), about the same as the 2nd<br>Houndmaster Grebmar, Blackrock Depths, about 26% a run | - |
| Chest | *without Tailoring:* [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.5% less<br>crafted, Tailoring | [Felcloth Robe](https://www.wowhead.com/forever/item=14106), about 1.0% less<br>crafted, Tailoring | - |
| Wrist | *without Tailoring:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.2% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about 1.0% less<br>crafted, Tailoring | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.4% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Felcloth Pants](https://www.wowhead.com/forever/item=14107), about 0.7% less<br>crafted, Tailoring | - |
| Feet | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about 0.1% less<br>crafted, Tailoring | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd<br>crafted, Tailoring | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about the same<br>auction house | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.2% less<br>auction house | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.8% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 1.1% less<br>quest: Trolls of a Feather<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 0.5% less<br>quest: Trolls of a Feather<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 2.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Stoneflower Staff](https://www.wowhead.com/forever/item=18353), about the same as the 2nd<br>dungeon, Tendris Warpwood, Dire Maul | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 8% (cap 17%).*
*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 62.6.

<details>
<summary>The True BiS set</summary>

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20069) **PvP** | battleground (The League of Arathor, Exalted), The League of Arathor reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.6% less<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about the same as the 2nd<br>crafted, Tailoring | - |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691), about the same<br>Vectus, Scholomance, about 3.9% a run | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.5% less<br>Cannon Master Willey, Stratholme, about 20% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.1% less<br>crafted, Tailoring | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.5% less<br>crafted, Tailoring | - |
| Back | *without the raids:* [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411), about 0.2% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.4% less<br>crafted, Tailoring | [Felcloth Robe](https://www.wowhead.com/forever/item=14106), about 1.0% less<br>crafted, Tailoring | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.8% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.2% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Highlander's Cloth Girdle](https://www.wowhead.com/forever/item=20047) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Honored), The League of Arathor reputation | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about 1.1% less<br>crafted, Tailoring | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.4% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Sentinel's Silk Leggings](https://www.wowhead.com/forever/item=22752) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze | - |
| Feet | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about 0.1% less<br>crafted, Tailoring | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd<br>crafted, Tailoring | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.1% less<br>auction house | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.8% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 1.0% less<br>quest: Trolls of a Feather | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 0.5% less<br>quest: Trolls of a Feather | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.6% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 2.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 6.9% (cap 17%).*
*Currency: 125 Tarnished Undermine Reals.*

</details>

<details>
<summary>Horde set</summary>

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Dryad's Wrist Bindings](https://www.wowhead.com/forever/item=19595) **PvP** | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Ironbark Staff](https://www.wowhead.com/forever/item=20220) **PvP** | battleground (The Defilers, Exalted), The Defilers reputation | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.6% less<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about the same as the 2nd<br>crafted, Tailoring | - |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691), about the same<br>Vectus, Scholomance, about 3.9% a run | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.5% less<br>Cannon Master Willey, Stratholme, about 20% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.1% less<br>crafted, Tailoring | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.5% less<br>crafted, Tailoring | - |
| Back | *without the raids:* [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411), about 0.2% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.4% less<br>crafted, Tailoring | [Felcloth Robe](https://www.wowhead.com/forever/item=14106), about 1.0% less<br>crafted, Tailoring | - |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)*, about 0.8% less<br>crafted, Tailoring | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about the same as the 2nd<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.2% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Defiler's Cloth Girdle](https://www.wowhead.com/forever/item=20163) **PvP**, about 0.7% less<br>battleground (The Defilers, Honored), The Defilers reputation | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about 1.1% less<br>crafted, Tailoring | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.4% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Outrider's Silk Leggings](https://www.wowhead.com/forever/item=22747) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | - |
| Feet | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about 0.1% less<br>crafted, Tailoring | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd<br>crafted, Tailoring | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.5% less<br>auction house | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.1% less<br>auction house | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.8% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937), about 1.6% less<br>Darkmaster Gandling, Scholomance, about 2.4% a run | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 2.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 6.9% (cap 17%).*
*Currency: 125 Tarnished Undermine Reals.*

</details>

</details>

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) | General Drakkisath, Blackrock Spire, about 22% a run | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Neck | [Orb of the Darkmoon](https://www.wowhead.com/forever/item=19426) | quest: 1200 Tickets - Orb of the Darkmoon | [Enchant Necklace - Spell Power](https://www.wowhead.com/forever/spell=1249057) |
| Shoulders | [Demonheart Spaulders](https://www.wowhead.com/forever/item=273942) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Fel Cape](https://www.wowhead.com/forever/item=279269) *(a raid reward, from 2026-12-09)* | crafted, Tailoring (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Chest | [Robe of the Void](https://www.wowhead.com/forever/item=14153) *(you need Tailoring)* | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Wrist | [Netherpearl Cuffs](https://www.wowhead.com/forever/item=254067) *(you need Tailoring)* | crafted, Tailoring | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Felcloth Gloves](https://www.wowhead.com/forever/item=18407) | crafted, Tailoring | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Leggings of Torment](https://www.wowhead.com/forever/item=22342) | Tier 0.5 chain, Lord Valthalak, Blackrock Spire | [Arcanum of Focus](https://www.wowhead.com/forever/item=18330) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) | Golem Lord Argelmach, Blackrock Depths, about 23% a run | [Mystic Rugged Armor Kit](https://www.wowhead.com/forever/item=252487) |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(not obtainable yet, as far as we know: use the 2nd best)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | quest: Harnessing Shadows | - |
| Main hand | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) | Darkmaster Gandling, Scholomance, about 2.4% a run | [Enchant 2H Weapon - Spellblasting](https://www.wowhead.com/forever/spell=1219580) |
| Ranged/relic | [Skul's Ghastly Touch](https://www.wowhead.com/forever/item=13396) | Skul, Stratholme, about 29% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727), about 0.6% less<br>dungeon, Magistrate Barthilas, Stratholme | [Felcloth Hood](https://www.wowhead.com/forever/item=14111), about the same as the 2nd<br>crafted, Tailoring | - |
| Neck | [Dark Advisor's Pendant](https://www.wowhead.com/forever/item=18691), about the same<br>Vectus, Scholomance, about 3.9% a run | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.5% less<br>Cannon Master Willey, Stratholme, about 20% a run | Cerulean Dye x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 0.1% less<br>crafted, Tailoring | [Felcloth Shoulders](https://www.wowhead.com/forever/item=14112), about 0.5% less<br>crafted, Tailoring | - |
| Back | *without the raids:* [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411), about 0.2% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hide of the Wild](https://www.wowhead.com/forever/item=18510), about 0.8% less<br>crafted, Leatherworking | - |
| Chest | *without Tailoring:* [Robe of Winter Night](https://www.wowhead.com/forever/item=14136), about 0.4% less<br>crafted, Tailoring | [Felcloth Robe](https://www.wowhead.com/forever/item=14106), about 1.0% less<br>crafted, Tailoring | - |
| Wrist | *without Tailoring:* [Sublime Wristguards](https://www.wowhead.com/forever/item=18497), about 0.8% less<br>Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Runecloth Cuffs](https://www.wowhead.com/forever/item=254123), about the same as the 2nd<br>crafted, Tailoring | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146), about 0.2% less<br>crafted, Tailoring | [Hands of Power](https://www.wowhead.com/forever/item=13253), about 0.7% less<br>Quartermaster Zigris, Blackrock Spire, about 10% a run | - |
| Waist | [Black Waistcord](https://www.wowhead.com/forever/item=254087) *(you need Tailoring)*, about 1.1% less<br>crafted, Tailoring | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about the same as the 2nd<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170), about 0.4% less<br>Highlord Omokk, Blackrock Spire, about 15% a run | [Felcloth Pants](https://www.wowhead.com/forever/item=14107), about 0.8% less<br>crafted, Tailoring | - |
| Feet | [Black Sandals](https://www.wowhead.com/forever/item=254113) *(you need Tailoring)*, about 0.1% less<br>crafted, Tailoring | [Venomspew Footpads](https://www.wowhead.com/forever/item=275606), about the same as the 2nd<br>crafted, Tailoring | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.4% less<br>auction house | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Finger | [Maiden's Circle](https://www.wowhead.com/forever/item=13001), about 0.1% less<br>auction house | **Alliance:** [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545), about the same as the 2nd<br>quest: The Princess Saved? | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.8% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 1.0% less<br>quest: Trolls of a Feather<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Briarwood Reed](https://www.wowhead.com/forever/item=12930), about 0.3% less<br>Jed Runewatcher, Blackrock Spire, about 37% a run | **Alliance:** [Abyss Shard](https://www.wowhead.com/forever/item=20534), about 0.5% less<br>quest: Trolls of a Feather<br>**Horde:** [Jewel of the Guard Captain](https://www.wowhead.com/forever/item=270225), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534), about 2.2% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25% | [Stoneflower Staff](https://www.wowhead.com/forever/item=18353), about the same as the 2nd<br>dungeon, Tendris Warpwood, Dire Maul | Blood of Heroes, Purple Lotus x6 |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938), about 0.2% less<br>Darkmaster Gandling, Scholomance, about 13% a run | [Ritssyn's Wand of Bad Mojo](https://www.wowhead.com/forever/item=22408), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | - |

*Hit: spells 6.9% (cap 17%).*
*Currency: 125 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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)
- True Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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)
- True BiS: [full raid](https://wowsims.com/forever/warlock/dps/#eJzMWF9sU9cZ93fvzfXx5yR2PiCYA4yLS2m44HB9jRGQUhz+jTHaRS0tU4MAJ3YSk+Ab2WbAnhhqp6llMFG1A4Q0SNmW0kFRtrGGp7GHifLE0LqpjIcqHaKaton1oQ+Zpk3n2I5t4iRAVrX3wfH9zvmd73d+55zfd2Kcx8APATCgCfZAD/TDYYAfAJwFGASgWtmqiNZVwF9ZwlS/hx9AN/v3RQjcn4FuNvJjCJyOocbeuuNHjd19tQF19kE68Iv16Gavn4LAv1rQze4dBxHR2N3jgG72+0sSrbNLO/PhG+cANXbuPfF55aYY6O0fiY53z0Dgny3oQpX9sSdo+6+nmv7RZ33e0XZsAF4DdXjQdwKUzztOg3Kv9QJ4jqbuvu27vOVY6jK80nsfhgd965mcAcTgqrLAjkYty7KtcCQqP8Ihy4pathWxrHDIil5X1JuKd0T572JsQQ93Y02Th/2wPdg8pCxlKs0fUjgDwtNKsYXjhdJ3hjpqIat5Ndaj+hm4gm6sQTUUztJivmgEFuKCF1Lp7r7k8mf39+VSxvZ4pjuZMzbsz2STxjanO9VJFm9Gv1nPgNQRcPEaVBHCIzAHZ+eRRcxGZ3sBoXFljYvW8hZspmUYMBtZDSlbXbx+VPeiZ6Pj7DNyqc5eOWpN+ajcgyr7i0aKX6HlPDS+wwgEsLGCaSnrz4GfBzwJ/E1A7xAw1NibRyEA+CrQEcAFo/o85N/Y159xvpNMGC/0xBPOAWO905czvpl2DqTRc0PTUWOHP2krwg9/0hYA/DrfhL7bei1q7MjrQIq/JgBomxZTqe4qYCnMp1iK4hc6SH3x/r7dTn/OsC17ZSgcDtnWGqOzJ57uTiYMJ2PEE4lkwug4ZOR6kkbGycVzKSdtZJPxTGeP0ZRNJo14V1dfqlOEQwcy8c7eUCaeSoSKXUP5rs17s056CWdcR81/5aaf3gU+CHgG+ClAH9V9xXXq52ncxXeO333YQqtxsbmIqTRnVG/Ema37nP3pnOF0GWJ3ZY2+ZFeu2NcXrEOvXdpZFS8j4EXPBsfpSzgH0lmK8gg+ZT7JaqY6VmI7M9SbVPb9oyBhTbQYG0wfU0npcIlTimrEelKG8rtfhlZaWdHWpLN32uke8L/CEfgYUG8C9tGlNv4h8FuAy8iUp0Yn7w2VjTXK+dhYf1v3ospOtovJBACfpjVT975W7F14z0sRAExQxyToWaM6oX99n+MkjM37M4eM55PxxCEsns3KRZljzmYaefeW1BX7DpVwlLzcMzbtgGruntp16nktuoM1qN5WXX8DFy3jJgbJkO+FBuYabxBbNVT8HvPv2oQ20cO7cCe9jN6gB912jeSKJm/C2iAiG4BCRGiiVnWtuqAXPXZ+NtfaJQW1jEJUTJrdPwbSAC1qrsw0JbrYRN/iz+Im2oCNfGY5YmwkKcIt5kIhlZSl5jWmMG38mHlRqI0/hxuotYLCyXacaVLBn/GEeyzKgwFsHNVnYEMqbUQPGRnhTeKARbYXVvJkOw0A/wngW0BvQPmI9cFaxKt66f0BgqKiTDSrmUEaPwFcQfaj8yxMO8534w56scCCjbGYz+fm9auechEPVkyianqZQjFPKRMXQ3FWnqCF1RY+P1z+jNhj20ao81CAYpMsleJslCNOtqPPrCsgpIqrS+u2l/fIMyAXyhanXmPX3gCcZc4oILwn3KVwhasLE5GWmi8dd85CMfC7Mv8YA5sf6eUGOwz8CuC7QIOAMf4MLqUlyM0AUyt9Q3plOJqtNO5xTp7gHQVdSisXxudoG9Ko7sO6HaIyGhudXNZ4sR9X8hXYMKrXY23rvn6jtdtJHxLhfMHbEU/lUuluY4OTzWWNzRnnu8m0sSUZz+SE3v7/nPHRL4FfBvwp0MDU3CPWVNyLha2S+xbaXJW72BRVuOerXyX3NieXctKS9fCgj4aAvwd4Hugc4Dq+Fk1qkk79AGu5C1d9aaQ37c8ke+OCNLv42Tb6DfBfAb4D9LP/xzbp4HuqsN5GW6uyXsHtaqznj+ocA5WsS4VRMr9zFqiXp3AX7ZQlciLGtp0dT3IJPYVk+sX94WV5t0AtvMqyJrtA2LPK6hKxE+58ZbDXVL8QUXBIWcA0ahhS6plSspJolpewSye7+1HdDa3sImf3VnFdeom2S7X1MrUj0r01ct/QhWPWFE22IuqpGmWFqL1s/EWEAtSIngEoiF+8mt45C/ZLDywriVJaZ3uLFigkL77mL0f4BF+I9XZt0blKe+mWNmZndn/ltqA9tOvBcaQN50ndPwb4jPk002jukBJgCnkG3IU491woduGyEWissFwr/N8Wbo5m7WasL2UU+4/mDSlzGFDZAGVI+8/KZG5G7yv81wrON+cWrjczRnX/gxnkiZ5hNjBddsmTFh6Iy80QU+lrQ8pcpkwILweI++VCc0FhpNlDykymklxRu7zbWrPlIcadED5xlsj0spTD7T8o1b12GpoODz6ipsODk812TJThwceZrf1wWSLTy1IOr6JpvhQ8vqaigDySphIwtaay2+NrOkWWyPSylMPtD5WJC9U0dBUO+0i6CsBD6Cq6TUPXybNEppelHP6pch3uK4nvqS75rI6dVhAZ6oYSgy1G8LjqEWHX4a5Yg/jrcjXH5pw+JZ4P1i3sks+f1tmfKgHNWGf+VnF9KU8uVvz2hT6LL37heVbLz+fPx1oLgdge8RPxKZAvro/XmSp7f/b6sl+SLVgFMdgCbfBt6IF+OAgHtf8NAEV6GVY=)

</details>

> **Note**
>
> 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The nine core items give most of the gain; the flask alone is worth about 15%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains were measured on 2026-12-11 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +14.7% | 2 |
| Elixir of Shadow Power | +40 shadow damage, 1 hour | +3.5% | 14 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +3.1% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +2.5% | 26 |
| Wizard Oil (main hand) | +24 spell damage, 30 min | +2.1% | 8 |
| Demonic Rune | restores mana (costs some health), once a pull | +1.9% | 20 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +1.7% | 14 |
| Greater Firestone (main hand) | +17 fire damage on your weapon; your own stone | +1.7% | 8 |
| Major Spellblasting Potion | +47 spell damage, 30 sec, once a pull | +1.4% | 20 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Elixir of Shadow Power**: Alchemy 250. Maria Lumere in Stormwind sells the recipe, one at a time (Wowhead Forever, read 2026-12-11).
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.
- **Wizard Oil (main hand)**: Enchanting.
- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Greater Firestone (main hand)**: Conjure it before the raid.
  Forever lets a stone or oil and a poison, firestone or scroll sit on one weapon together (the official simulator models both), so this hand carries both.
- **Major Spellblasting Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Cerebral Cortex Compound | +25 Intellect, 1 hour | +0.7% | 14 |
| Greater Mageblood Elixir | +20 mana every 5 sec, 1 hour | +0.5% | 14 |

<details>
<summary>Where they come from</summary>

- **Cerebral Cortex Compound**: A Blasted Lands turn-in (the quests The Basilisk's Bite and Infallible Mind). It binds when picked up.
- **Greater Mageblood Elixir**: Alchemy. Nina Surefire in Redridge Mountains sells the recipe for 120 Merchant's Favor, and it needs Friendly with the Azeroth Commerce Authority (Wowhead Forever, read 2026-12-11).

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Elixir of Shadow Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 8 × Wizard Oil
- [ ] 20 × Demonic Rune
- [ ] 14 × Elixir of the Mongoose
- [ ] Greater Firestone (conjure it before the raid)
- [ ] 20 × Major Spellblasting Potion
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
  - Kreeg's Stout Beatdown added: -0.1% / -0.1% (seeds 1 / 2)
- **What was left out, and why.**
  - Brilliant Wizard Oil and Mageblood Elixir need the Zandalar Tribe, which Forever does not have yet.
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Shadow Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Greater Mageblood Elixir, 1 Elixir of Shadow Power, 1 Greater Arcane Elixir, 4 Lobster Stew, 1 Cerebral Cortex Compound, 2 Wizard Oil (main hand).
  - Per boss pull: 1 each of Major Spellblasting Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Greater Mageblood Elixir, Elixir of Shadow Power, Greater Arcane Elixir, Lobster Stew, Cerebral Cortex Compound.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Builds that play as a hybrid

<details>
<summary>Builds with 30+ points here that are ranked on a hybrid's page</summary>

- Shadow Bolt hybrid — SM/Ruin with Affliction's dots (30/0/21): 30+ points in Affliction, but it plays as the [Shadow Bolt hybrid](shadow-bolt-hybrid.md); it is ranked there
- Shadow Bolt hybrid (optimized) (30/0/21): 30+ points in Affliction, but it plays as the [Shadow Bolt hybrid](shadow-bolt-hybrid.md); it is ranked there

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

