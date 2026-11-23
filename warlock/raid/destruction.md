# Destruction Warlock — Raid (group)

[Warlock](../README.md) > [Raid (group)](README.md) > Destruction

> **Being checked:** the play check (what each build presses, and what does nothing) found a problem in Destruction — Incinerate, Succubus out (differs from a fresh conversion of upstream's file: destro.apl.json: groups: 4 lines in a fresh conversion, 4 in ours (lines differ)). The builds and numbers on this page may change when it is fixed.

**[Destruction — Incinerate, Succubus out](../research/raid/builds/destruction-succubus-raid.md)** (18/0/33) — [open the talent tree](https://talentsforever.com/warlock/60/2550002013--0050355103101351-12)

**Other setups of this spec.** The spec's best build for each other setup, in a full raid:

- Shadow Bolt: [Destruction — Raid](../research/raid/builds/destruction-ml-raid.md) (9/11/31, 812 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warlock/60/252-0050203001-055031500310035-12)
- Incinerate: [Destruction — Incinerate](../research/raid/builds/destruction-incinerate-raid.md) (9/11/31, 779 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warlock/60/153-0050203001-0050245103101351-12)

## How to play

**Setup, before the pull:** **Summon Succubus** and keep it out all fight. Keep **Demon Armor** on you.

**Before the pull:** **Soul Fire**, **Immolate**.

**Talents with no line below:** **Bane of Havoc**: taken because Incinerate requires it.

**Then press the first one that is ready**, top to bottom:

1. **Bane of Doom** (timing: see below)
2. **Amplify Curse** when Bane of Doom is not on the target and Bane of Agony is not on the target (timing: see below); no global cooldown, so press it alongside the others
3. **Bane of Agony**: keep it on the target, when Bane of Doom is not on the target
4. **Immolate** and **Corruption**: keep them on the target
5. **Conflagrate** when Immolate is on the target or Shadow is not active
6. **Shadowburn**
7. **Life Tap** when your mana is below 35%, until the last 60 seconds of the fight
8. **Incinerate**

**Incinerate** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Searing Pain**: in the last 3 seconds of the fight, when there is no time left for another **Incinerate**
- **Curse of the Elements**: about 1 time a fight

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Destruction in a raid keeps its dots and a bane on the boss and fills with **Incinerate**: **Bane of Doom** while its minute can still land, else **Bane of Agony** with **Amplify Curse**; **Immolate** and **Corruption** kept up; **Conflagrate** and **Shadowburn** whenever they are ready (each lights up **Shadow and Flame**: 20% more Shadow damage for 20 seconds after a Conflagrate, 20% more Fire after a Shadowburn); **Incinerate** otherwise. The Succubus stays out, **Demon Armor** is on and **Curse of the Elements** is your curse. 882 DPS in a full raid. This is the official simulator's own Destruction build and list (its Destro preset), which the page starts from since 2026-11-20.

**Why it works**

- Before the pull: **Demon Armor**, the Succubus out and **Soul Fire** as the opener. Bring Soul Shards: **Shadowburn** costs one, and the simulator starts each fight with 32.
- **Incinerate** is the filler (40 casts, 35% of the damage): 25% more damage on a target with your **Immolate**, and **Bane** takes 0.5 seconds off its cast.
- **Immolate** and **Corruption** kept up (12 and 10 casts; 13% and 12%): **Aftermath** adds 50% to Immolate's first hit, and **Improved Corruption** makes Corruption instant and 10% stronger.
- **Conflagrate** whenever Immolate is up (16 casts, 11%): **Shadow and Flame** keeps your Immolate on the target and gives you 20% more Shadow damage for 20 seconds, and **Fire and Brimstone** adds 25% critical chance to it.
- **Shadowburn** whenever it is ready (11 casts, 6%): instant, and through **Shadow and Flame** 20% more Fire damage for 20 seconds.
- **Bane of Doom** (2 casts, 9%) while more than a minute of the fight is left, since it lands after a minute; then **Bane of Agony** (3 casts, 5%), with **Amplify Curse** for 50% more. **Curse of the Elements** sits beside the bane: 10% more Fire and Shadow damage.
- **Life Tap** below 35% mana until the last minute; **Improved Life Tap** adds 20% to each tap. **Searing Pain** only when an Incinerate would not land before the boss dies.

**Caveats**

- This build keeps the Succubus out instead of sacrificing a demon: its melee and **Lash of Pain** are about 7% of the damage. If it dies, summon it again.
- One **Curse of the Elements** per boss: if another warlock keeps it up, take the curse your raid needs instead.
- Moving: **Corruption**, **Conflagrate**, **Shadowburn**, the banes and **Life Tap** are instant.
- Several targets: **Bane of Havoc** on a second target copies 15% of your damage to it; **Hellfire** and **Rain of Fire** for packs. The simulator's fights are one boss.

**When to change it**

- In the last minute no new **Bane of Doom**: **Bane of Agony** instead.
- In the last seconds, **Searing Pain** in place of an **Incinerate** that would not land.
- On two targets, **Bane of Havoc** on the second.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Affliction | 18 | Improved Life Tap 2, Suppression 5, Improved Corruption 5, Improved Bane of Agony 2, Amplify Curse 1, Pandemic 3 |
| Destruction | 33 | Bane 5, Cataclysm 3, Aftermath 5, Ruin 5, Shadowburn 1, Agonizing Flames 3, Conflagrate 1, Bane of Havoc 1 (needed for Incinerate), Fire and Brimstone 3, Shadow and Flame 5, Incinerate 1 |

## The numbers

**How this pick was checked:** a short check on 2026-11-20 (the simulator's build; every one-move and chain-move neighbour raced in a full raid, two rounds; nothing better). A full search, talents and rotation in turns until stable, follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 881 |

**By gear tier** (this build in the best set each tier allows, full raid, 5,000 fights; [every spec](../../_reference/dps-rankings.md)):

| Gear | Full raid DPS | In |
|---|---|---|
| Quests and dungeons | 778 | its own set |
| Pre-BiS | 851 | its own set |
| Raid BiS | 887 | its own set |

*Each tier's number is this build in its own tier set, in a lower tier's set, or in the standard set when every item of it is allowed in the tier, whichever is best. The tier sets were chosen for the builds and rotations of before 2026-11-20 and are being made again for this build.*

**The gear** (each tier's own set; average item level: Quests and dungeons 59.7; Pre-BiS 62.2; Raid BiS 64.1; each item opens its Wowhead page, with where it drops and its enchant):

| Slot | Quests and dungeons | Pre-BiS | Raid BiS |
|---|---|---|---|
| Head | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727) · *Magistrate Barthilas, Stratholme*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11648) | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) · *General Drakkisath, Blackrock Spire*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11648) | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) · *General Drakkisath, Blackrock Spire*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11648) |
| Neck | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) · *Cannon Master Willey, Stratholme* | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) · *Cannon Master Willey, Stratholme* | [Choker of the Fire Lord](https://www.wowhead.com/forever/item=18814) · *Ragnaros, Molten Core* |
| Shoulders | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) · *Balnazzar, Stratholme* | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) · *Tailoring* | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050) · *Tailoring* |
| Back | [Spritecaster Cape](https://www.wowhead.com/forever/item=11623) · *Houndmaster Grebmar, Blackrock Depths* | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) · *sold by Pix Xizzix* | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) · *sold by Pix Xizzix* |
| Chest | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385) · *Immol'thar, Dire Maul*<br>+ [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) | [Robe of the Void](https://www.wowhead.com/forever/item=14153) · *Tailoring*<br>+ [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) | [Robe of the Void](https://www.wowhead.com/forever/item=14153) · *Tailoring*<br>+ [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) · *Guard Mol'dar, Dire Maul*<br>+ [Enchant Bracer - Greater Intellect](https://www.wowhead.com/forever/spell=13825) | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) · *Guard Mol'dar, Dire Maul*<br>+ [Enchant Bracer - Greater Intellect](https://www.wowhead.com/forever/spell=13825) | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) · *Guard Mol'dar, Dire Maul*<br>+ [Enchant Bracer - Greater Intellect](https://www.wowhead.com/forever/spell=13825) |
| Hands | [Hands of Power](https://www.wowhead.com/forever/item=13253) · *Quartermaster Zigris, Blackrock Spire* | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) · *Tailoring* | [Gloves of Spell Mastery](https://www.wowhead.com/forever/item=14146) · *Tailoring* |
| Waist | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662) · *Ok'thor the Breaker, Blackrock Depths* | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) · *Tailoring* | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) · *Tailoring* |
| Legs | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) · *Highlord Omokk, Blackrock Spire*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11648) | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) · *Highlord Omokk, Blackrock Spire*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11648) | [Flarecore Leggings](https://www.wowhead.com/forever/item=19165) · *Tailoring*<br>+ [Lesser Arcane Amalgamation](https://www.wowhead.com/forever/item=11648) |
| Feet | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) · *Golem Lord Argelmach, Blackrock Depths*<br>+ [Enchant Boots - Minor Speed](https://www.wowhead.com/forever/spell=13889) | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) · *Golem Lord Argelmach, Blackrock Depths*<br>+ [Enchant Boots - Minor Speed](https://www.wowhead.com/forever/spell=13889) | [Omnicast Boots](https://www.wowhead.com/forever/item=11822) · *Golem Lord Argelmach, Blackrock Depths*<br>+ [Enchant Boots - Minor Speed](https://www.wowhead.com/forever/spell=13889) |
| Finger | [Songstone of Ironforge](https://www.wowhead.com/forever/item=12543) · *quest: The Princess's Surprise* | [Warden's Signet of Brilliance](https://www.wowhead.com/forever/item=275982) · *The Watchers reputation* | [Ring of Spell Power](https://www.wowhead.com/forever/item=19147) · *Lucifron, Molten Core* |
| Finger | [Eye of Orgrimmar](https://www.wowhead.com/forever/item=12545) · *quest: The Princess Saved?* | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) · *Prince Skaldrenox, Silithus* | [Ring of Spell Power](https://www.wowhead.com/forever/item=19147) · *Lucifron, Molten Core* |
| Trinket | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) · *quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde)* | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) · *sold by Pix Xizzix* | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) · *sold by Pix Xizzix* |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) · *quest: Harnessing Shadows* | [Eye of the Beast](https://www.wowhead.com/forever/item=13968) · *quest: General Drakkisath's Demise (Alliance) or quest: For The Horde! (Horde)* | [Talisman of Ephemeral Power](https://www.wowhead.com/forever/item=18820) · *Magmadar, Molten Core* |
| Main hand | [Witchblade](https://www.wowhead.com/forever/item=13964) · *Darkmaster Gandling, Scholomance*<br>+ [Enchant Weapon - Spell Power](https://www.wowhead.com/forever/spell=22747) | [Sageblade](https://www.wowhead.com/forever/item=22383) · *Blacksmithing*<br>+ [Enchant Weapon - Spell Power](https://www.wowhead.com/forever/spell=22747) | [Sageblade](https://www.wowhead.com/forever/item=22383) · *Blacksmithing*<br>+ [Enchant Weapon - Spell Power](https://www.wowhead.com/forever/spell=22747) |
| Off hand | [Spirit of Aquementas](https://www.wowhead.com/forever/item=11904) · *quest: It's Dangerous to Go Alone* | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) |
| Ranged/relic | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) · *Darkmaster Gandling, Scholomance* | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) · *Darkmaster Gandling, Scholomance* | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) · *Darkmaster Gandling, Scholomance* |

*Molten Core is not in Forever: no raid is open yet, and the raids of 2026-12-09 are The Barrow Deeps, Hyjal Summit and Onyxia's Lair. These sets still count raid gear (Quests and dungeons: Enchant Weapon - Spell Power (Molten Core); Pre-BiS: Enchant Weapon - Spell Power (Molten Core); Raid BiS: Choker of the Fire Lord, Flarecore Leggings, Ring of Spell Power, Talisman of Ephemeral Power, Enchant Weapon - Spell Power (Molten Core)). The gear lists are being made again.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Quests and dungeons: [full raid](https://wowsims.com/forever/warlock/dps/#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); Pre-BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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); Raid BiS: [full raid](https://wowsims.com/forever/warlock/dps/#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).

**Points that do nothing for this spec:** **Bane of Havoc** (1) is needed for **Incinerate**.

## Other builds of this spec

- [Destruction — Incinerate](../research/raid/builds/destruction-incinerate-open-raid.md) (10/11/30, 771 DPS in a full raid) — [open the talent tree](https://talentsforever.com/warlock/60/253-0050203001-055030500310035-12)

## Builds that play as a hybrid

- Shadow Bolt hybrid — Fire (9/11/31): 30+ points in Destruction, but it plays as the [Shadow Bolt hybrid](shadow-bolt-hybrid.md); it is ranked there

---
*Generated by `_reference/data/render_modes.py` on 2026-11-23 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 57df2a7 (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*The live client is 1.60.1.71037 (2026-11-20); these pages are on 1.60.1.70938; an update follows.*

