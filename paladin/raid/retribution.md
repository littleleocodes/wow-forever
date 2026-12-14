# Retribution Paladin — Raid (group)

[Paladin](../README.md) > [Raid (group)](README.md) > Retribution

**✅ Recommended** for raid (the best paladin spec here, or within 3% of it).

**[Retribution — Unsealed Wrath](../research/raid/builds/retribution-unsealed-wrath-raid.md)** (14/6/31) — [open the talent tree](https://talentsforever.com/paladin/60/050250002-501-05233011201301351-12)

**Points with no effect on a boss:** **Unyielding Faith** (1) is a tier point for **Champion of the Light**; **Repentance** (1; on trash: puts the enemy target in a state of meditation, incapacitating them for up to 6 sec) is needed for **Unsealed Wrath**.

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Retribution Aura**, **Seal of the Crusader**.

**Keep up all fight:** **Seal of Command**, **Seal of Righteousness**, **Retribution Aura**.

**Talents with no line below:** **Repentance**: taken because Unsealed Wrath requires it.

**Then press the first one that is ready**, top to bottom:

1. **Judgement**; no global cooldown, so press it alongside the others
2. **Hammer of Wrath** when the target is below 20% health
3. **Consecration**
4. **Holy Strike** when Judgement is on cooldown

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Retribution in a raid twists seals: you swap between **Seal of Righteousness** and **Seal of Command** around every swing so each hit carries both, press **Judgement** on cooldown, and give the remaining global cooldowns to **Consecration**, **Holy Strike** and, under 20% health, **Hammer of Wrath**.

**Why it works**

- Only one seal can be active, so keeping up two seals means a twist: with **Unsealed Wrath**, your swings store a copy of your active seal, and landing a swing under a different seal spends the copies. The full rotation casts **Seal of Righteousness** in the last 0.4 seconds before each swing and **Seal of Command** after the swing, in any global cooldown that **Hammer of Wrath**, **Consecration** and **Holy Strike** do not need: about 12 of each a fight in the simulator. Before the pull the list puts up **Seal of the Crusader** for your first **Judgement** (the simulated raid assigns you the Crusader judgement); the twist starts after it.
- Press **Judgement** every time it is ready, whichever seal is up. It is off the global cooldown, comes back every 8 seconds with **Improved Judgement**, no longer uses up your seal in Forever, and **Sanctified Judgement** returns 60% of the seal's mana cost; in the simulator your judgements are about a ninth of your damage, most of them landing while **Seal of Command** is up (Judgement of Command 8%, Judgement of Righteousness 3%).
- **Hammer of Wrath** goes first once the boss is below 20% health: instant with **Champion of the Light**'s 5 points (1 second off its 1-second cast), it comes back every 6 seconds, and at about 500 Holy damage plus a share of your spell damage it is your biggest single hit.
- **Consecration** comes before **Holy Strike** while you have at least a quarter of your mana: on a single boss it deals 312 Holy damage over 8 seconds plus a share of your spell damage, about a tenth of your damage in the simulator, and **Holy Conduit** makes it 40% cheaper.
- **Holy Strike** sits last but is not a real filler: it has a 10-second cooldown, so press it whenever it is ready (20 mana, and **Sacred Arbiter** adds 20% to it). The global cooldowns between your other buttons go to the seal swaps.
- **Seal of Command** is always rank 4: every rank adds the same 70% of weapon damage, rank 4 costs 30 mana less, and the simulator measured it 0.3% better than rank 5. When mana runs low the full rotation steps down: **Seal of Righteousness** rank 7 below half mana, **Seal of Command** rank 2 below 30%, a rank 1 **Consecration** below a quarter, and no seal swaps at all below 15%.

**Caveats**

- The twist rests on the simulator's reading of **Unsealed Wrath**: your swings store up to 3 copies of your active seal for 15 seconds, and landing a swing under a different seal spends them. This rotation dates from before that talent replaced Twist of Light, and the raid runs test it again.
- All those swaps cost mana. The full-raid numbers assume the raid's **Blessing of Wisdom**, Mana Spring and other paladins' judgements of **Seal of Wisdom** and **Seal of the Crusader** on the boss; with only your own buffs the simulator keeps **Seal of Righteousness** up and twists on every swing only while your mana is above about two thirds.
- Forever weakens ranks far below your level, and the simulator applies an assumed formula (TBC's) since 2026-10-09. **Seal of Command** rank 4 and **Seal of Righteousness** rank 7 are close enough to 60 to lose nothing, but rank 1 **Consecration** keeps only a bit over half of its spell damage bonus, so it is a low-mana stopgap only; the game may also lower a low rank's chance to trigger effects, which no simulator models.
- Several targets: only **Consecration** spreads (its bonus damage hits the first four enemies in it); your seals, judgements and **Holy Strike** stay on one target.
- The full rotation also has a **Holy Shock** line (after **Holy Strike**) for builds that take it, worth several percent there in the simulator; this build has no **Holy Shock**, so skip it.

**When to change it**

- If you cannot time your swings (no swing timer, high latency), skip the swaps: keep **Seal of Righteousness** up, judge it on cooldown and press **Consecration** and **Holy Strike**. How much that costs on the current beta build was not measured.
- Against an Undead or Demon boss, add **Exorcism** on cooldown (15 seconds, 40% cheaper with **Holy Conduit**): it hits harder than **Holy Strike**. The simulated target is a Beast, so where it fits best was not measured.
- When you have to leave melee range, keep pressing **Judgement** (10 yards) and, under 20%, **Hammer of Wrath** (30 yards); your seals only work on swings.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Holy | 14 | Divine Strength 5, Reverence 2, Improved Seals 5, Holy Conduit 2 |
| Protection | 6 | Divine Intellect 5, Precision 1 |
| Retribution | 31 | Benediction 5, Improved Judgement 2, Conviction 3, Sanctified Judgement 3, Unyielding Faith 1 (tier point: needed to reach Champion of the Light), Seal of Command 1, Pursuit of Justice 2, Sacred Arbiter 1, Two-Handed Weapon Specialization 3, Repentance 1 (needed for Unsealed Wrath), Vengeance 3, Champion of the Light 5, Unsealed Wrath 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

</details>

## The numbers

<details>
<summary>DPS, how the build was checked, and the three gear lists</summary>

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 937 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page):

| List | DPS | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 811 | - |
| True Pre-BiS | 937 | +15.6% over Easy Pre-BiS |
| True BiS | 937 | +15.6% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.4.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404) | The Unforgiven, Stratholme, about 19% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Lightforge Spaulders](https://www.wowhead.com/forever/item=16729) | The Beast, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Lightforge Breastplate](https://www.wowhead.com/forever/item=16726) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Heartflame Gauntlets](https://www.wowhead.com/forever/item=280028) | Cinder, The Shaper's Terrace, about 50% a run | - |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Lightforge Legplates](https://www.wowhead.com/forever/item=16728) | Baron Rivendare, Stratholme, about 8.6% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Hippogryph Hide Boots](https://www.wowhead.com/forever/item=260185) | quest: Blackmaw Counter-Offensive | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) |
| Ranged/relic | [Libram of Truth](https://www.wowhead.com/forever/item=22400) | Magmus, Blackrock Depths, about 16% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Helm of the Executioner](https://www.wowhead.com/forever/item=22411), about 0.8% less<br>Baron Rivendare, Stratholme, about 18% a run | [Eye of Rend](https://www.wowhead.com/forever/item=12587), about 1.1% less<br>Warchief Rend Blackhand, Blackrock Spire, about 15% a run | - |
| Neck | [Tempest Talisman](https://www.wowhead.com/forever/item=18317), about 0.4% less<br>dungeon, Hydrospawn, Dire Maul | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929), about the same as the 2nd<br>dungeon, Pyroguard Emberseer, Blackrock Spire | Pyrite x4, Rosecap x4 |
| Shoulders | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374), about 1.0% less (loses the Lightforge Armor 3-piece bonus)<br>Ramstein the Gorger, Stratholme, about 11% a run | [Death's Clutch](https://www.wowhead.com/forever/item=14503), about the same as the 2nd (loses the Lightforge Armor 3-piece bonus)<br>dungeon, Ras Frostwhisper, Scholomance | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496), about the same<br>Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about the same as the 2nd<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Ogre Forged Hauberk](https://www.wowhead.com/forever/item=18530), about 0.1% less (loses the Lightforge Armor 3-piece bonus)<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944), about the same as the 2nd (loses the Lightforge Armor 3-piece bonus)<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Wrist | [Slashclaw Bracers](https://www.wowhead.com/forever/item=13211), about 0.5% less<br>Halycon, Blackrock Spire, about 24% a run | [Blackmist Armguards](https://www.wowhead.com/forever/item=12966), about the same as the 2nd<br>The Beast, Blackrock Spire, about 21% a run | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gordok's Gauntlets](https://www.wowhead.com/forever/item=18367), about 0.4% less<br>quest: Unfinished Gordok Business | [Gordok's Gloves](https://www.wowhead.com/forever/item=18368), about the same as the 2nd<br>quest: Unfinished Gordok Business | - |
| Waist | [Brigam Girdle](https://www.wowhead.com/forever/item=13142), about the same<br>General Drakkisath, Blackrock Spire, about 22% a run | [Clutch of Andros](https://www.wowhead.com/forever/item=13956), about 0.3% less<br>Kirtonos the Herald, Scholomance, about 19% a run | - |
| Legs | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498), about 0.1% less (loses the Lightforge Armor 3-piece bonus)<br>Goraluk Anvilcrack, Blackrock Spire, about 24% a run | [Eldritch Reinforced Legplates](https://www.wowhead.com/forever/item=18380), about 0.8% less (loses the Lightforge Armor 3-piece bonus)<br>dungeon, Prince Tortheldrin, Dire Maul | - |
| Feet | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102), about 0.2% less<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Omnicast Boots](https://www.wowhead.com/forever/item=11822), about the same as the 2nd<br>Golem Lord Argelmach, Blackrock Depths, about 23% a run | - |
| Finger | [Engraved Band](https://www.wowhead.com/forever/item=260219), about the same<br>quest: Blackmaw Reclamation | **Alliance:** [Magni's Will](https://www.wowhead.com/forever/item=12548), about the same as the 2nd<br>quest: The Princess's Surprise<br>**Horde:** [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about the same as the 2nd<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.1% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314), about the same as the 2nd<br>Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | **Alliance:** [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run<br>**Horde:** [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 0.2% less<br>quest: Job Opening: Guard Captain of Revantusk Village | **Alliance:** [Counterattack Lodestone](https://www.wowhead.com/forever/item=18537), about 1.0% less<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 25%<br>**Horde:** [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.6% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | **Alliance:** [Thunderbrew's Boot Flask](https://www.wowhead.com/forever/item=744), about 1.1% less<br>quest: Sweet Amber<br>**Horde:** [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about 1.1% less<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Main hand | [Malown's Slam](https://www.wowhead.com/forever/item=13393), about 0.8% less<br>Postmaster Malown, Stratholme, about 17% a run | [Demonshear](https://www.wowhead.com/forever/item=13348), about the same as the 2nd<br>Grand Crusader Dathrohan, Stratholme, about 18% a run | Essence of Air x4; Timbermaw Hold, Friendly |
| Ranged/relic | not raced | not raced | - |

*Hit: melee (main hand) 7.9% of 8%; spells 7.9% (cap 17%).*
*Set bonuses on: Lightforge Armor (2pc), Lightforge Armor (3pc).*

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.7.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Soulforge Bracers](https://www.wowhead.com/forever/item=226970) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Soulforge Gauntlets](https://www.wowhead.com/forever/item=226975) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Soulforge Belt](https://www.wowhead.com/forever/item=226971) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Stalwart Helm](https://www.wowhead.com/forever/item=250599), about 0.6% less<br>crafted, Blacksmithing | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.8% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Tempest Talisman](https://www.wowhead.com/forever/item=18317), about 0.4% less<br>dungeon, Hydrospawn, Dire Maul | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | **Alliance:** [Highlander's Lamellar Spaulders](https://www.wowhead.com/forever/item=20058) **PvP**, about 0.9% less (loses the Soulforge Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about 0.9% less (loses the Soulforge Armor 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.3% less<br>Baron Rivendare, Stratholme, about 14% a run | Essence of Fire |
| Chest | [Soulforge Breastplate](https://www.wowhead.com/forever/item=226973), about 0.6% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about 0.2% less (loses the Soulforge Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.4% less (loses the Soulforge Armor 4-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | **Alliance:** [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | Essence of Earth x4 |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232), about 0.8% less (loses the Soulforge Armor 4-piece bonus)<br>Urok Doomhowl, Blackrock Spire, about 24% a run | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.1% less (loses the Soulforge Armor 4-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Champion's Legplates](https://www.wowhead.com/forever/item=250598), about the same<br>crafted, Blacksmithing | [Sentinel's Lamellar Legguards](https://www.wowhead.com/forever/item=22753) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze | - |
| Feet | *without the auction house:* **Alliance:** [Highlander's Lamellar Greaves](https://www.wowhead.com/forever/item=20049) **PvP**, about 0.7% less<br>battleground (The League of Arathor, Revered), The League of Arathor reputation<br>**Horde:** [Defiler's Lamellar Greaves](https://www.wowhead.com/forever/item=20181) **PvP**, about 0.7% less<br>battleground (The Defilers, Revered), The Defilers reputation | [Soulforge Warboots](https://www.wowhead.com/forever/item=226974), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.5% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.1% less<br>crafted, Enchanting | **Alliance:** [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275), about the same as the 2nd<br>quest: Saving Sharpbeak<br>**Horde:** [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.2% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without the auction house:* The Blackrock Slicer, about 0.4% less<br>Spirestone Battle Lord, Blackrock Spire, about 47% a run | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP**, about 1.7% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | Righteous Orb x2 |
| Ranged/relic | [Libram of Law](https://www.wowhead.com/forever/item=272435), about 1.0% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Libram of Truth](https://www.wowhead.com/forever/item=22400), about the same as the 2nd<br>Magmus, Blackrock Depths, about 16% a run | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Soulforge Armor (2pc), Soulforge Armor (3pc), Soulforge Armor (4pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run; Lord Alexei Barov (2.3%) and Lady Illucia Barov (1.0%) drop it too | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Vindicator's Belt](https://www.wowhead.com/forever/item=272404) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Stalwart Helm](https://www.wowhead.com/forever/item=250599), about 0.6% less<br>crafted, Blacksmithing | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.8% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Tempest Talisman](https://www.wowhead.com/forever/item=18317), about 0.4% less<br>dungeon, Hydrospawn, Dire Maul | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.1% less<br>crafted, Tailoring | [Spaulders of Containment](https://www.wowhead.com/forever/item=287022), about the same as the 2nd<br>world drop: the auction house | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.3% less<br>Baron Rivendare, Stratholme, about 14% a run | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.7% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Dawn Armor](https://www.wowhead.com/forever/item=252483), about 1.0% less<br>crafted, Leatherworking | - |
| Wrist | [Vambraces of the Sadist](https://www.wowhead.com/forever/item=13400), about 0.4% less<br>Timmy the Cruel, Stratholme, about 16% a run | [Gordok Bracers of Power](https://www.wowhead.com/forever/item=18533), about the same as the 2nd<br>dungeon, Tribute, Dire Maul | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.4% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Heartflame Gauntlets](https://www.wowhead.com/forever/item=280028), about the same as the 2nd<br>Cinder, The Shaper's Terrace, about 50% a run | Essence of Earth x4 |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232), about 0.8% less<br>Urok Doomhowl, Blackrock Spire, about 24% a run | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.1% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Champion's Legplates](https://www.wowhead.com/forever/item=250598), about the same<br>crafted, Blacksmithing | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498), about 0.5% less<br>Goraluk Anvilcrack, Blackrock Spire, about 24% a run | - |
| Feet | *without the auction house:* [Battlechaser's Greaves](https://www.wowhead.com/forever/item=12555), about 0.8% less<br>dungeon, Blackrock Depths | [Death Knight Sabatons](https://www.wowhead.com/forever/item=18692), about the same as the 2nd<br>dungeon, Marduk Blackpool, Scholomance | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.5% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.1% less<br>crafted, Enchanting | **Alliance:** [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275), about the same as the 2nd<br>quest: Saving Sharpbeak<br>**Horde:** [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.2% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583), about 1.9% less<br>Warchief Rend Blackhand, Blackrock Spire, about 16% a run | [Blackblade of Shahram](https://www.wowhead.com/forever/item=12592), about 2.7% less<br>General Drakkisath, Blackrock Spire, about 1.7% a run | Righteous Orb x2 |
| Ranged/relic | [Libram of Law](https://www.wowhead.com/forever/item=272435), about 1.0% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Libram of Truth](https://www.wowhead.com/forever/item=22400), about the same as the 2nd<br>Magmus, Blackrock Depths, about 16% a run | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Currency: 250 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.7.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Soulforge Bracers](https://www.wowhead.com/forever/item=226970) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Soulforge Gauntlets](https://www.wowhead.com/forever/item=226975) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Soulforge Belt](https://www.wowhead.com/forever/item=226971) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop))* | auction house | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Stalwart Helm](https://www.wowhead.com/forever/item=250599), about 0.6% less<br>crafted, Blacksmithing | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.8% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | **Alliance:** [Highlander's Lamellar Spaulders](https://www.wowhead.com/forever/item=20058) **PvP**, about 0.9% less (loses the Soulforge Armor 4-piece bonus)<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about 0.9% less (loses the Soulforge Armor 4-piece bonus)<br>battleground (The Defilers, Exalted), The Defilers reputation | **Alliance:** [Theramore Pauldrons](https://www.wowhead.com/forever/item=271955) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Darkspear Pauldrons](https://www.wowhead.com/forever/item=272105) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.3% less<br>Baron Rivendare, Stratholme, about 14% a run | Essence of Fire |
| Chest | [Soulforge Breastplate](https://www.wowhead.com/forever/item=226973), about 0.6% less<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about the same as the 2nd<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | - |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP**, about 0.2% less (loses the Soulforge Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.4% less (loses the Soulforge Armor 4-piece bonus)<br>dungeon, Scarlet Abbot, Scarlet Monastery | **Alliance:** [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP**, about the same as the 2nd (loses the Soulforge Armor 4-piece bonus)<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | Essence of Earth x4 |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232), about 0.8% less (loses the Soulforge Armor 4-piece bonus)<br>Urok Doomhowl, Blackrock Spire, about 24% a run | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.1% less (loses the Soulforge Armor 4-piece bonus)<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Champion's Legplates](https://www.wowhead.com/forever/item=250598), about the same<br>crafted, Blacksmithing | [Sentinel's Lamellar Legguards](https://www.wowhead.com/forever/item=22753) **PvP**, about the same as the 2nd<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze | - |
| Feet | *without the auction house:* [Justice Greaves](https://www.wowhead.com/forever/item=273911), about 0.1% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Justice Sabatons](https://www.wowhead.com/forever/item=273919), about 0.5% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.5% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.1% less<br>crafted, Enchanting | **Alliance:** [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275), about the same as the 2nd<br>quest: Saving Sharpbeak<br>**Horde:** [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.2% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | *without the auction house:* The Blackrock Slicer, about 0.4% less<br>Spirestone Battle Lord, Blackrock Spire, about 47% a run | [The Unstoppable Force](https://www.wowhead.com/forever/item=19323) **PvP**, about 1.7% less<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | Righteous Orb x2 |
| Ranged/relic | [Libram of Law](https://www.wowhead.com/forever/item=272435), about 1.0% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Libram of Truth](https://www.wowhead.com/forever/item=22400), about the same as the 2nd<br>Magmus, Blackrock Depths, about 16% a run | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Soulforge Armor (2pc), Soulforge Armor (3pc), Soulforge Armor (4pc).*
*Currency: 150 Tarnished Undermine Reals.*

</details>

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run; Lord Alexei Barov (2.3%) and Lady Illucia Barov (1.0%) drop it too | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) |
| Waist | [Vindicator's Belt](https://www.wowhead.com/forever/item=272404) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Stalwart Helm](https://www.wowhead.com/forever/item=250599), about 0.6% less<br>crafted, Blacksmithing | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404), about 1.8% less<br>The Unforgiven, Stratholme, about 19% a run | - |
| Neck | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about 0.1% less<br>quest: 1200 Tickets - Amulet of the Darkmoon | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | Sulfuric Acid x4, Bauxite x4 |
| Shoulders | [Mantle of the Timbermaw](https://www.wowhead.com/forever/item=19050), about 1.1% less<br>crafted, Tailoring | [Justice Spaulders](https://www.wowhead.com/forever/item=273910), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Howler's Furs](https://www.wowhead.com/forever/item=272414), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.3% less<br>Baron Rivendare, Stratholme, about 14% a run | Essence of Fire |
| Chest | [Savage Gladiator Chain](https://www.wowhead.com/forever/item=11726), about 0.7% less<br>Gorosh the Dervish, Blackrock Depths, about 7.8% a run | [Onyxia Scale Breastplate](https://www.wowhead.com/forever/item=15141), about the same as the 2nd<br>Onyxia's Lair, Leatherworking | - |
| Wrist | [Vambraces of the Sadist](https://www.wowhead.com/forever/item=13400), about 0.4% less<br>Timmy the Cruel, Stratholme, about 16% a run | [Tranquil Wristguards](https://www.wowhead.com/forever/item=279256), about the same as the 2nd<br>crafted, Leatherworking (raid materials: Hyjal Summit and The Barrow Deeps) | Essence of Undeath x12, Purple Lotus x2 |
| Hands | [Gloves of Holy Might](https://www.wowhead.com/forever/item=867), about 0.4% less<br>dungeon, Scarlet Abbot, Scarlet Monastery | [Heartflame Gauntlets](https://www.wowhead.com/forever/item=280028), about the same as the 2nd<br>Cinder, The Shaper's Terrace, about 50% a run | Essence of Earth x4 |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232), about 0.8% less<br>Urok Doomhowl, Blackrock Spire, about 24% a run | [Ban'thok Sash](https://www.wowhead.com/forever/item=11662), about 1.1% less<br>Ok'thor the Breaker, Blackrock Depths, about 24% a run | - |
| Legs | [Champion's Legplates](https://www.wowhead.com/forever/item=250598), about the same<br>crafted, Blacksmithing | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498), about 0.5% less<br>Goraluk Anvilcrack, Blackrock Spire, about 24% a run | - |
| Feet | *without the auction house:* [Justice Greaves](https://www.wowhead.com/forever/item=273911), about 0.1% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Justice Sabatons](https://www.wowhead.com/forever/item=273919), about 0.5% less<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.5% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408), about 0.1% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339), about the same as the 2nd<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | - |
| Trinket | [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) *(you need Enchanting)*, about 0.1% less<br>crafted, Enchanting | **Alliance:** [Cleansed Vilebranch Medallion](https://www.wowhead.com/forever/item=270275), about the same as the 2nd<br>quest: Saving Sharpbeak<br>**Horde:** [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120), about the same as the 2nd<br>quest: Job Opening: Guard Captain of Revantusk Village | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), about 0.2% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Hand of Justice](https://www.wowhead.com/forever/item=11815), about 0.5% less<br>Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Main hand | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583), about 1.9% less<br>Warchief Rend Blackhand, Blackrock Spire, about 16% a run | [Blackblade of Shahram](https://www.wowhead.com/forever/item=12592), about 2.7% less<br>General Drakkisath, Blackrock Spire, about 1.7% a run | Righteous Orb x2 |
| Ranged/relic | [Libram of Law](https://www.wowhead.com/forever/item=272435), about 1.0% less<br>Pix Xizzix, for Tarnished Undermine Reals | [Libram of Truth](https://www.wowhead.com/forever/item=22400), about the same as the 2nd<br>Magmus, Blackrock Depths, about 16% a run | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Currency: 250 Tarnished Undermine Reals.*

</details>

</details>

<details>
<summary>Open each list in the simulator</summary>

The community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate.

- Easy Pre-BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV11sFF8V3zM7O3t7tsu2t9t2ein/jiuFdnXrzKxrsHx0aVH5sHEtUTAxwrQ77S7Z7tSZaVNeTG2iIhJJfDGgonwkNo1YhRdoJDEkJsirpgIBY/aJBw0VEx72ycxst/tBPyRC/vehvT333HPP+d37+50OdhJoAhEk6IGzkIEpmAO4APArgAUA2uiucs7qPmAr7YRv4piNAnmeEV+1oEDuzoo/SyJPns4DCuTnGfE/+9FPVuZBfOMYLujiv/cjT57/qBl58uQ2oJ88mQdnr588XQ2Jl5zN15cAefL7i4Be8osJZ/pbZ/OvR8WVMHqQJ3NLEFGbHmV7Vq6H5DejqdVdF8F7fyH0E+DejF4Fcv/MTe032rPDi+C/lF1cgB9nV+H+QmiQuOlDEpa5LjkhqwlZltVYQlZickKNx2VFUWUlLivxhPKI4wvci1bcizsLIGLb4TE7O6PZuqRZVnYir6clbdrUIgQF5GOqbKGE4UVoxlBRaERMTedykqnlJ/Qqj93YUYA2DKdMfUo6qWs5yRiXhozJSS2fjvjRh95Y3MJPY1cBOpHVeI1kJzK2bkxbed2yIg3oR19M6UtY2IudBejA9iHNsiupnZtOT+iTet6ucqW7WQR3RBoRXxM/+noIeZEqQAiDw8aMLtmGNKnndJ12sHYMFgVEcuqL0sS0ZqaZgDxZugZugI+inUSgXL+HhYtCM4aO6DntvDSsnTNMaeiI1e+hgyyJn2UqdkTbCdDAVY6g0OMlSw/ACYScbGFrtIV4qe+1nyNe5uIj96kWW3ekOfotbSp3xpiyJVVWPxdT5Fhc6ZfGMg6iackwJS2d1tPS6HnJzuiSadianTXykqVr5lhG6rF0XTJ1O5aesmLlxVhpse+cZeR7Gbqn+cgfbgL9MjuOA/RgXdkYjASw4QasVY+7igJD8biDrGTqWi5rTUpTpmHrY050VoaUdrNPYntRCCM9mTGmc2nJ1MdN3cpIJ42htUPv3YSt3EZcN0L+dA1oC2suwA5sHDLylj5mumXSEAsWAJF8YdYwx7LWpOiNdm/2QmmANbjJ+ciDVPTIpi+F9rK9uLMoiNh2VLM2cHCTEshfr0F0bOM3TE+wY3iQ7seuyK4tQ6FYFFqx5WuWXh+iAlD0FmzFAfo9YPOAM9Te/rSPisJO7Kg+rSYUKuwz2Blhm2eFoUgQAwXiJAfkp7+EygVF/87XM2gV2L8ALwH9IWydV3VEHGYntkggEpG2LWM93OW5VInoBc6PvkljRlfoN8uT1kWg2FQUghgYdghfUikaNAPY8JqUqU7WSe+P+NC7zHtomTHO491h1sgIXQH2F0CLfnvrgh1pqIHSybQe222uorYwtVyY+v8WVqJbfWFzwL6Dcaps/8hq84rTL5Un75pXXQrRdIXn9DT7Op6gx1wB9VHfQ25dQN1m0BwNOeI86nEIj15F7q4XMTfLG1AO7vj1CORxKpqtk5hvsFPv96R1uVUjm2FI3fi2Oa2rXRtefpVD9xZMqHLreKtD0bUmpIaru3TJqibUcO0t+dCLkFAPVNoClWmfi4pQ18AUq2yuAkvuUyz1+9xGvYC+AvrP9877frYPA8+EdapiL92LgTtQMYjRNsLTwHLFxEoPCZPs0Nv0/BTtxeAzAcvOYimCQAMPgTj/w/0gJQJzcVK26ZHq442AGKF3Ofo7zj19u1Lf0oqaVA+xA++o45ti56pBNXYlQw12rqmM3VfZV/4HaasC0929BiaUwfxbBcz4dmAObr5G90R3E542LJbZyFrvcJRwtOGGv2xxNP0l9whWufR3vR53hJPLwCOHnshlb4Nj8MyNJ5ud3x5PX7Lj6hVn/HngE+PuWBlQX3IiLw1E/8h5PpZhJ8uzDzr23P7g53ze/TlyK3l4zZA863x0XQH3D88/BqJecq99sOrbTIZ9kISjkILTkIEpmIVZ/r8DADb/BBA=)
- True Pre-BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV11sU28Z73N6evru6bpuL9129jLYsTLYqp3nnFqD42NlQ+XDxTqiYGKEs/VsLel65jndMm7M1ChqiCReYBgRlHGxLCoKkrBFjCGaIFckGiQYlNQbLlicmHDRxMSc03X9YB+SP+T/XrSnz/v0+fi97+/35GA7gUYQQYIuOAMpmIAZgO8B/BRgHoDWO7ucvbsX2N9aCd/IsXMokOfDYt6HArk9LT4RkCeXl/3oJVceNYr/2Yde8offBMR/NqCXzC77xX/blmvLfvHbQeTJFcfzd3cCdgAvWbzfJP6jAXny30uAPLn0qBHd5CdjyJNf/xJQIOc94ssGdCFP5u5ASG18kO56/LOA/Ho4sbLjB+BenA/8CLjXw7NAFk/PaT/Xnh5aAO+F9MI8/DC9AovzgX7i9ABxWOI65JisxmRZViMxWYnIMTUalRVFlZWorERjygOOz3PPmnEPbs+DiC2HRnLpKS2nS5plpceyelLSJk0tRFBAPqLKFkoYXIAmDBSEesTEZCYjmVp2TK/w2IVteWjBYMLUJ6QTupaRjFFpwBgf17LJkBc96I5ELfw4duShHVmV11B6LJXTjUkrq1tWqA696IkoPTELu7E9D23YOqBZuXJpZyeTY/q4ns1VuNJdLIQNoXrEV8SLni5CniXyEED/oDGlSzlDGtczuk7bWCv6CwIiOflZaWxSM5PMPtSbV8EJsDPcTgTK9bpYsCA0YeCwntHOSYPaWcOUBg5bvS7az+L4SaZiW7iVAPXNcgSFLje5eQ/sQMjJFjaHtxE39bzycsTNHHzkHtVia440Q7+mTWROGxM5SZXVT0UUORJVeqWRlI1oUjJMSUsm9aQ0fE7KpXTJNHJaLm1kJUvXzJGU1GXpumTquUhywoqUNiPFzZ6zlpHtZuhk85DfzgH9PDuGffRATdvoD/mw7jqsdo87CgJD8ZiNrGTqWiZtjUsTppHTR+zorAQp7WQfxdaCEER6ImVMZpKSqY+aupWSThgDq0nvzsFmbkOOGyF/vAp0G2vKQwPWDxhZSx8xnTZpgPnzgEg+M22YI2lrXHSHOze6odTH6pziPOReInx4w5tCu9ke3F4QRGw5olnrODhFCeQvVyE8sv4dpsfZUTxA92FHaMemoVAsCM247UuWXhuiDFD4BmzGAfodYN8CnKK5rbPtLAjbsa0yW1UoVNgnsD3ENq4KAyE/+vLELg7Ij69B+YDCf+drGbQCbBnwAtDvw+Z1VUbEQXZ8kwJCIWnLNtbCXZxJFIme57zoGTemdIV+tfTQvAAUGwuCH32DNuGLKkX9pg/rXpES1cka6b0hD7qXeBctMca+vA1mlYzQx8D+DGjRr2/esC0NVVDaldZiu8VRVDemlhpTP2hjRbrVNjYD7BsYpcrWl6y6rij9XOnhbeuqKSGcLPOcnmJfxuP0qCOgHuq5z60JqDMMmsIBW5yHXTbh0a3InbUi5lR5HUrBbb8ugTxMhNM1EvMVdvLdZlqTWzW0EYbUiZ8zJ3W1Y93Dr3Do3IQJFW5tb0woujqE1GDllC5a1ZgarD4lD7oRYur+8ligMu1xUBFqBphilcwVYMk9iqV+l1tvFtB/AX35znnfy/ai76mwRlXspnvQdwvKBjHcQnjqWyqbWPEiYZwdfJOeH6Pd6H8qYMlZLEYQqO8+EOTJk/MJEZiDk7LFjFQfrgfEEL3N0V9xTvatWn1DK6pKPcj2v6WOb4idowaV2BUNVdg5phJ2X2Rf+D+krQJM59+rYEIJzL+WwYxuBWb/xnt0d3gX4WndQomNrPkWRwlH6657SxZb019wD2CFS37T7XJWML4EPHLoCl1019kG18xovMn+drl64m2zl+31p76PjDrrcZ/6ghN5qS/8e871oaxcvPT0XtfuX7z3PJ92PoduxA+tGuJn7Devy+D8cD3vC7vJ3db+ihc0GfZCHI5AAk5BCiZgGqb5/w0Akk4Ghw==)
- True BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV11sU28Z73N6evru6bpuL9129jLYsTLYqp3nnFqD42NlQ+XDxTqiYGKEs/VsLel65jndMm7M1ChqiCReYBgRlHGxLCoKkrBFjCGaIFckGiQYlNQbLlicmHDRxMSc03X9YB+SP+T/XrSnz/v0+fi97+/35GA7gUYQQYIuOAMpmIAZgO8B/BRgHoDWO7ucvbsX2N9aCd/IsXMokOfDYt6HArk9LT4RkCeXl/3oJVceNYr/2Yde8offBMR/NqCXzC77xX/blmvLfvHbQeTJFcfzd3cCdgAvWbzfJP6jAXny30uAPLn0qBHd5CdjyJNf/xJQIOc94ssGdCFP5u5ASG18kO56/LOA/Ho4sbLjB+BenA/8CLjXw7NAFk/PaT/Xnh5aAO+F9MI8/DC9AovzgX7i9ABxWOI65JisxmRZViMxWYnIMTUalRVFlZWorERjygOOz3PPmnEPbs+DiC2HRnLpKS2nS5plpceyelLSJk0tRFBAPqLKFkoYXIAmDBSEesTEZCYjmVp2TK/w2IVteWjBYMLUJ6QTupaRjFFpwBgf17LJkBc96I5ELfw4duShHVmV11B6LJXTjUkrq1tWqA696IkoPTELu7E9D23YOqBZuXJpZyeTY/q4ns1VuNJdLIQNoXrEV8SLni5CniXyEED/oDGlSzlDGtczuk7bWCv6CwIiOflZaWxSM5PMPtSbV8EJsDPcTgTK9bpYsCA0YeCwntHOSYPaWcOUBg5bvS7az+L4SaZiW7iVAPXNcgSFLje5eQ/sQMjJFjaHtxE39bzycsTNHHzkHtVia440Q7+mTWROGxM5SZXVT0UUORJVeqWRlI1oUjJMSUsm9aQ0fE7KpXTJNHJaLm1kJUvXzJGU1GXpumTquUhywoqUNiPFzZ6zlpHtZuhk85DfzgH9PDuGffRATdvoD/mw7jqsdo87CgJD8ZiNrGTqWiZtjUsTppHTR+zorAQp7WQfxdaCEER6ImVMZpKSqY+aupWSThgDq0nvzsFmbkOOGyF/vAp0G2vKQwPWDxhZSx8xnTZpgPnzgEg+M22YI2lrXHSHOze6odTH6pziPOReInx4w5tCu9ke3F4QRGw5olnrODhFCeQvVyE8sv4dpsfZUTxA92FHaMemoVAsCM247UuWXhuiDFD4BmzGAfodYN8CnKK5rbPtLAjbsa0yW1UoVNgnsD3ENq4KAyE/+vLELg7Ij69B+YDCf+drGbQCbBnwAtDvw+Z1VUbEQXZ8kwJCIWnLNtbCXZxJFIme57zoGTemdIV+tfTQvAAUGwuCH32DNuGLKkX9pg/rXpES1cka6b0hD7qXeBctMca+vA1mlYzQx8D+DGjRr2/esC0NVVDaldZiu8VRVDemlhpTP2hjRbrVNjYD7BsYpcrWl6y6rij9XOnhbeuqKSGcLPOcnmJfxuP0qCOgHuq5z60JqDMMmsIBW5yHXTbh0a3InbUi5lR5HUrBbb8ugTxMhNM1EvMVdvLdZlqTWzW0EYbUiZ8zJ3W1Y93Dr3Do3IQJFW5tb0woujqE1GDllC5a1ZgarD4lD7oRYur+8ligMu1xUBFqBphilcwVYMk9iqV+l1tvFtB/AX35znnfy/ai76mwRlXspnvQdwvKBjHcQnjqWyqbWPEiYZwdfJOeH6Pd6H8qYMlZLEYQqO8+EOTJk/MJEZiDk7LFjFQfrgfEEL3N0V9xTvatWn1DK6pKPcj2v6WOb4idowaV2BUNVdg5phJ2X2Rf+D+krQJM59+rYEIJzL+WwYxuBWb/xnt0d3gX4WndQomNrPkWRwlH6657SxZb019wD2CFS37T7XJWML4EPHLoCl1019kG18xovMn+drl64m2zl+31p76PjDrrcZ/6ghN5qS/8e871oaxcvPT0XtfuX7z3PJ92PoduxA+tGuJn7Devy+D8cD3vC7vJ3db+ihc0GfZCHI5AAk5BCiZgGqb5/w0Akk4Ghw==)

</details>

> **Notes on the lists**
>
> - True BiS: Destiny (on the auction house) with Crusader, or The Blackrock Slicer, about 0.4% less.
> - True Pre-BiS: Destiny (on the auction house) with Crusader, or The Blackrock Slicer, about 0.4% less.
> - The simulator's own Unsealed Wrath build: 941 (+0.39% against this page's 937), level within the 0.5% the pages use.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which.

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The nine core items give most of the gain; the flask alone is worth about 7%.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion and one rune each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 45% of them.
> The gains were measured on 2026-12-12 in this page's True Pre-BiS set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of Supreme Power | +150 spell damage, 2 hours | +6.6% | 2 |
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +2.7% | 14 |
| Shadow Oil (main hand) | a chance on hit to deal Shadow damage (a proc), 30 min | +2.4% | 8 |
| Dragonbreath Chili | breathes fire on your target now and then (a proc), 10 min | +1.7% | 34 |
| Juju Power | +30 Strength, 30 min | +1.5% | 18 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +1.5% | 14 |
| Elixir of Holy Power | +40 holy damage, 1 hour | +1.4% | 14 |
| R.O.I.D.S. | +25 Strength, 1 hour | +1.3% | 14 |
| Bear Bruscitti | +20 Strength (Well Fed), 15 min | +1.0% | 26 |

Each gain is what you lose without the item, all the others on. The gains do not add up.

<details>
<summary>Where they come from</summary>

- **Flask of Supreme Power**: Alchemy. The recipe comes from Scholomance or Pix Xizzix.
- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Shadow Oil (main hand)**: Alchemy.
  Dense Weightstone instead, if your main hand weapon is a blunt weapon (mace or staff): it does not fit this set's Destiny. Not raced.
- **Dragonbreath Chili**: Cooking.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.
- **Greater Arcane Elixir**: Alchemy.
- **Elixir of Holy Power**: Alchemy.
- **R.O.I.D.S.**: A Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages). It binds when picked up.
- **Bear Bruscitti**: Cooked; the recipe drops in Winterspring.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +0.8% | 34 |
| Major Spellblasting Potion | +47 spell damage, 30 sec, once a pull | +0.6% | 20 |

<details>
<summary>Where they come from</summary>

- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Major Spellblasting Potion**: Alchemy. The recipe needs Honored with the Azeroth Commerce Authority and Merchant's Favor (not confirmed).

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Demonic Rune | restores mana (costs some health), once a pull | about 0 | 20 |

<details>
<summary>Where they come from</summary>

- **Demonic Rune**: It binds when picked up. It drops from satyrs and demons, best at the Jadefire camps in Felwood (Classic's drop, not checked in Forever).
  Dark Rune is the one you can buy on the auction house: it does the same and shares the Demonic Rune's cooldown, so carry one of them.

</details>

### Shopping list for one raid night

- [ ] 2 × Flask of Supreme Power
- [ ] 14 × Elixir of the Mongoose
- [ ] 8 × Shadow Oil
- [ ] 34 × Dragonbreath Chili
- [ ] 18 × Juju Power (turn-in)
- [ ] 14 × Greater Arcane Elixir
- [ ] 14 × Elixir of Holy Power
- [ ] 14 × R.O.I.D.S. (turn-in)
- [ ] 26 × Bear Bruscitti
- [ ] 34 × Juju Might (turn-in)
- [ ] 20 × Major Spellblasting Potion

Optional (marginal or about 0 in the model):

- [ ] 20 × Demonic Rune

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Limited Invulnerability Potion | to drop a boss's attention |
| Symbol of Kings | the Greater Blessings |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced against the other items for its spot in the official simulator, full raid, two seeds, in the consumable pass of 2026-11-29/30.
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS set, the page setting (full raid, 180 s fights), 12,000 fights on seeds 1 and 2, each item taken away in turn.
- **Raced against the set, not in it:**
  - Dark Rune for the Demonic Rune: about 0 / about 0 (seeds 1 / 2)
  - Kreeg's Stout Beatdown added: -0.2% / -0.2% (seeds 1 / 2)
  - Dense Sharpening Stone for Shadow Oil (main hand): -1.7% / -1.8% (seeds 1 / 2)
  - Gordok Green Grog added: about 0 / about 0 (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Elixir of Holy Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of Supreme Power, 1 Elixir of the Mongoose, 1 Elixir of Holy Power, 1 Greater Arcane Elixir, 4 Bear Bruscitti, 6 Dragonbreath Chili, 2 Juju Power, 6 Juju Might, 1 R.O.I.D.S., 2 Shadow Oil (main hand).
  - Per boss pull: 1 each of Major Spellblasting Potion, Demonic Rune.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Elixir of Holy Power, Greater Arcane Elixir, Bear Bruscitti, Dragonbreath Chili, Juju Power, Juju Might, R.O.I.D.S..
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay). A weapon oil or stone is counted as kept through death (Classic's rule; not checked in Forever). If yours is gone after a death, add one per death.

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Retribution — Raid (16/4/31)](../research/raid/builds/retribution-open-raid.md) (16/4/31, 927 DPS in a full raid) — [open the talent tree](https://talentsforever.com/paladin/60/0502510021-4-14232021201301351-12)
- [Retribution — Raid (9/14/28)](../research/raid/builds/retribution-ml-raid.md) (9/14/28, 780 DPS in a full raid) — [open the talent tree](https://talentsforever.com/paladin/60/05013-053020004-1523330100130033-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

