# Retribution Paladin — Raid (group)

[Paladin](../README.md) > [Raid (group)](README.md) > Retribution

**✅ Recommended** for raid (the best paladin spec here, or within 3% of it).

**[Retribution — Unsealed Wrath](../research/raid/builds/retribution-unsealed-wrath-raid.md)** (14/6/31) — [open the talent tree](https://talentsforever.com/paladin/60/050250002-501-05233011201301351-12)

**Points with no effect on a boss:** **Unyielding Faith** (1) is a tier point for **Champion of the Light**; **Repentance** (1; on trash: puts the enemy target in a state of meditation, incapacitating them for up to 6 sec) is needed for **Unsealed Wrath**.

## How to play

**Keep up all fight:** **Seal of Command**, **Seal of Righteousness**.

**Talents with no line below:** **Repentance**: taken because Unsealed Wrath requires it.

**Then press the first one that is ready**, top to bottom:

1. **Judgement**; no global cooldown, so press it alongside the others
2. **Hammer of Wrath** when the target is below 20% health
3. **Consecration**
4. **Holy Strike** when Judgement is on cooldown

Between these, your white swings do the rest.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Seal of the Crusader**: put it up at the start and keep it up
- **Retribution Aura**: put it up at the start and keep it up

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Retribution in a raid twists seals: you swap between **Seal of Righteousness** and **Seal of Command** around every swing so each hit carries both, judge **Seal of Righteousness** on cooldown, and give the remaining global cooldowns to **Consecration**, **Holy Strike** and, under 20% health, **Hammer of Wrath**.

**Why it works**

- Only one seal can be active, so keeping up two seals means a twist: with **Unsealed Wrath**, your swings store a copy of your active seal, and landing a swing under a different seal spends the copies. The full rotation casts **Seal of Righteousness** in the last 0.4 seconds before each swing and **Seal of Command** after the swing, in any global cooldown that **Hammer of Wrath**, **Consecration** and **Holy Strike** do not need: about 14 and 12 times a minute. Opening with **Seal of Command** means your very first swing already carries both.
- Press **Judgement** every time it is ready while **Seal of Righteousness** is up, whether or not the short list shows it. It is off the global cooldown, comes back every 8 seconds with **Improved Judgement**, no longer uses up your seal in Forever, and **Sanctified Judgement** returns 60% of the seal's mana cost; in the simulator the judgement of **Seal of Righteousness** is about an eighth of your damage. If it comes off cooldown while **Seal of Command** is up, judge anyway.
- **Hammer of Wrath** goes first once the boss is below 20% health: it takes 1 second to cast, it comes back every 6 seconds, and at about 500 Holy damage plus a share of your spell damage it is your biggest single hit.
- **Consecration** comes before **Holy Strike** while you have at least a quarter of your mana: on a single boss it deals 312 Holy damage over 8 seconds plus a share of your spell damage, about a sixth of your damage in the simulator, and **Holy Conduit** makes it 40% cheaper.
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
- Against an Undead or Demon boss, add **Exorcism** on cooldown (15 seconds, 40% cheaper with **Holy Conduit**): it hits harder than **Holy Strike**. The simulator's target is an Elemental, so where it fits best was not measured.
- When you have to leave melee range, keep pressing **Judgement** (10 yards) and, under 20%, **Hammer of Wrath** (30 yards); your seals only work on swings.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Holy | 14 | Divine Strength 5, Reverence 2, Improved Seals 5, Holy Conduit 2 |
| Protection | 6 | Divine Intellect 5, Precision 1 |
| Retribution | 31 | Benediction 5, Improved Judgement 2, Conviction 3, Sanctified Judgement 3, Unyielding Faith 1 (tier point: needed to reach Champion of the Light), Seal of Command 1, Pursuit of Justice 2, Sacred Arbiter 1, Two-Handed Weapon Specialization 3, Repentance 1 (needed for Unsealed Wrath), Vengeance 3, Champion of the Light 5, Unsealed Wrath 1 |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 948 |

> Note: Retribution's equal-tier set (raidsim/gear_opt.py, 2026-09-30) is caster gear: the simulator's stat weights value spell damage more than Strength for this spec, and the set leans on Forever launch items (Leafre's Ring of Precise Spell Power, +100 spell damage). In a full raid it also gains from both the physical and the spell buffs, and in Forever Curse of the Elements covers Holy (beta tooltip: 'Magic damage taken'). Check the launch items' availability before trusting the full-raid number.

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 819; True Pre-BiS 948 (+15.8% over Easy Pre-BiS); True BiS 948 (+15.8% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.4.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Mask of the Unforgiven](https://www.wowhead.com/forever/item=13404) | The Unforgiven, Stratholme, about 19% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Lightforge Spaulders](https://www.wowhead.com/forever/item=16729) | The Beast, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Lightforge Breastplate](https://www.wowhead.com/forever/item=16726) | General Drakkisath, Blackrock Spire, about 9.9% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Heartflame Gauntlets](https://www.wowhead.com/forever/item=280028) | Cinder, The Shaper's Terrace, about 50% a run | - |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232) | Urok Doomhowl, Blackrock Spire, about 24% a run | - |
| Legs | [Lightforge Legplates](https://www.wowhead.com/forever/item=16728) | Baron Rivendare, Stratholme, about 8.6% a run | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Hippogryph Hide Boots](https://www.wowhead.com/forever/item=260185) | quest: Blackmaw Counter-Offensive, Azshara | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Libram of Truth](https://www.wowhead.com/forever/item=22400) | Magmus, Blackrock Depths, about 16% a run | - |

*Hit: melee (main hand) 7.9% of 8%; spells 7.9% (cap 17%).*
*Set bonuses on: Lightforge Armor (2pc), Lightforge Armor (3pc).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 61.7.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Soulforge Bracers](https://www.wowhead.com/forever/item=226970) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Soulforge Gauntlets](https://www.wowhead.com/forever/item=226975) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Soulforge Belt](https://www.wowhead.com/forever/item=226971) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Highlander's Lamellar Greaves](https://www.wowhead.com/forever/item=20049), about 0.6% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop); otherwise The Blackrock Slicer, about 0.4% less)* | auction house, about 280 gold | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Soulforge Armor (2pc), Soulforge Armor (3pc), Soulforge Armor (4pc).*
*Currency: 150 Tarnished Undermine Reals.*

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Vindicator's Belt](https://www.wowhead.com/forever/item=272404) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Highlander's Lamellar Greaves](https://www.wowhead.com/forever/item=20049), about 0.6% less)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Currency: 250 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.7.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Soulforge Bracers](https://www.wowhead.com/forever/item=226970) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Soulforge Gauntlets](https://www.wowhead.com/forever/item=226975) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Soulforge Belt](https://www.wowhead.com/forever/item=226971) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Justice Greaves](https://www.wowhead.com/forever/item=273911), about as good)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) | Mother Smolderweb, Blackrock Spire, about 24% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop); otherwise The Blackrock Slicer, about 0.4% less)* | auction house, about 280 gold | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Soulforge Armor (2pc), Soulforge Armor (3pc), Soulforge Armor (4pc).*
*Currency: 150 Tarnished Undermine Reals.*

If you have the rank: honor-rank gear adds nothing to this list in the simulator (under 0.2% on two seeds).

**True BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Vindicator's Belt](https://www.wowhead.com/forever/item=272404) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(otherwise [Justice Greaves](https://www.wowhead.com/forever/item=273911), about as good)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Currency: 250 Tarnished Undermine Reals.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV11sE9kV9hnb45vjGCc3TjK5BDJ1CSRunc6M64qGn5iEtvw0qhvUQqWqMIknsZHjSWcmUXip0kgtlKJW6ksFbWn5kRpFpWnhBaLlBWklltddZQHBCvlpH3ZFlpV48NNqxnH8Q34WLWjvQ3Jz7rnnnvPd+30ng+0EGkAAEbrgFKRhAmYAzgH8C2AOgNY7q5y9uhvYUivxNHDMQp48SQvPm5Ant6aFvyXQQx7NAvLk72nh8z3oI0uzILy0Dec04bM96CFP/tiIHvLwBqCPPJwFe6+PPFoOChfszVcWAD3k/+cB3eQfY/b0v/bmfw8LSyF0oYfMLEBYabif6Vq6EpReDieXt50H95254F+Aezl8Ccidk9fU/6iPD8yD70Jmfg7+lFmGO3PBfuKkDwlY5DqkuKTEJUlSonFJjkpxJRaTZFmR5Jgkx+Lyfc6T55424y7cmgcBWw6MWJkp1dJE1TQzYzktJaqThhomyKMnqkgmihiah0YMFvh6xORkNisaam5Mq/DYgW15aMFQ0tAmxGOamhX1UXFAHx9Xc6mwD73ojsZM/DZ25KEdWZXXUGYsbWn6pJnTTDNchz70RuWeuInd2J6HNmwdUE2rnNrpydSYNq7lrApXuoOFcUu4HvEF8aG3i5CnyTwEMTCoT2mipYvjWlbTaBtrxUCBRyTHfyiOTapGivHoIQuXwQmwPdJOeMr1uliowDdi8KCWVc+Ig+pp3RAHDpq9LtrPEvhdpmBbpJUA9V/iCPJdbrJwF+xAyEkmNkeaiJt6X/g44mYOPlKPYrJVR5qlv1Insif1CUtUJOV7UVmKxuRecSRtI5oSdUNUUyktJQ6fEa20Jhq6pVoZPSeammqMpMUuU9NEQ7OiqQkzWlqMFhd7Tpt6rpuhc5qXvHMN6I/ZEeyj+2rKxkDYj3VXYaV63FbgGQpHbGRFQ1OzGXNcnDB0Sxuxo7MSpLSTfRNbC3wI6bG0PplNiYY2amhmWjymD6wcevsabOQ25LgR8u5loE2sMQ9bsH5Az5naiOGUSYMskAdE8oNp3RjJmOOCO9K53gulflbnJOcld5ORg+u+FNrNduHWAi9gyyHVXMPBSYonH1yGyMjab5geZYdxH92DHeFtG4ZCocA3Y9PPTK02RBmgyHXYiAP0d8BmAaeotflp2wv8VmyrPK0qFMrsO9geZutnhcFwAP15YicH5K//hPIFRT7y1DJoGdingBeA/gE2zqsyIg6yoxskEA6Lm5axGu7PM8ki0fOcD73j+pQm01+WJs3zQLGhwAfQP2gTvqhSNGD4se4FKVGdrJLeF/aie9HjoiXG2I93i1ElI3QJ2PuAJv31xgXb0lAFpZ1pLbabXEV1YUqpMOWrFlakW21hM8B+gzEqb/7IqvOK0R+VJq+bV00KkVSZ5/QE+zkepYcdAfVS7z1uVUCdZtAYCdriPOyyCY9uWeqsFTEny6tQCm77dfHkQTKSqZGYX7Djb/akVblVwuthSJ34ljGpKR1rXn6FQ+cGTKhwa3ulQ9GVJqSEKrt00arElVD1LXnRjRBX9pbbApVoj4MKX9PAZLNkrgBL6pFN5ffcWr2APgf6yRvnfS/bjf7H/CpVsZvuQv9NKBuESAvxUP9i2cSKDwkTbP+r9PwW7cbAYx5LzkIxAk/994DY/8OdTQrAHJzkTXqk8mAtIIboLY7+j3NO36zUV7SiKtX9bO9r6vi62DlqUIld0VCFnWMqYfdT9pMvIW0VYDq7V8CEEpgflsGMbQZm//prdGdkB/HQuvkSG1nzTY4SjtZd9ZUstqZ/zN2HZS71W7fLGaHEIniQQ1f4rLvONrhmRhON9m+XqyfRdumiPd7r+8aoM5b6lGec4BH7Irc519cyrERp9lbHzhtv7ZzvOz+HricOrBgSp+yPrYvg/OF61hdxk9ut/RXfZBLshgQcgiScgDRMwDRMc18MAD/VA/Y=); True Pre-BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV01sG1sV9hmPxzfHcZzcOsnkNm0G07SJwWFmjFFJf+ImBfpDhEkFLRKincST2JXjCTNOlG5QAEEBVSCxKGoqWmi6iCKg0FKpiSiLCqTSVSVQqYoKldm8RaOX1yd1YelJTzOO45/m51Wv1bsLe3zu8fn57v2+o8F2Ao0gggRdcAZSMAEzAD8B+A3APACtd3Y5e3cvsP+0Er6RY+dQIM+GxbwPBXJrWnwsIE8uLfvRSy4/bBTf34de8rc/B8T/N6CXzC77xfdsy9Vlv/jDIPLksuP519sBO4CXLN5rEv/XgDz54CIgTy4+bEQ3+fUY8uRPfwAUyHmP+LwBXciTudsQUhvvp7se/TYgvxxOrOz4GbgX5wO/BO7l8CyQxdNz2u+0J4cWwHshvTAPP0+vwOJ8oJ84PUAclrgOOSarMVmW1UhMViJyTI1GZUVRZSUqK9GYcp/j89zTZtyD2/MgYsuhkVx6SsvpkmZZ6bGsnpS0SVMLERSQj6iyhRIGF6AJAwWhHjExmclIppYd0ys8dmFbHlowmDD1CemErmUkY1QaMMbHtWwy5EUPuiNRCz+LHXloR1blNZQeS+V0Y9LK6pYVqkMveiJKT8zCbmzPQxu2DmhWrlza2cnkmD6uZ3MVrnQXC2FDqB7xBfGip4uQp4k8BNA/aEzpUs6QxvWMrtM21or+goBITn5ZGpvUzCSzD/XGFXAC7Ay3E4FyvS4WLAhNGDisZ7Rz0qB21jClgcNWr4v2szh+nqnYFm4lQH2zHEGhy01u3AU7EHKyhc3hbcRNPS+8HHEzBx+5R7XYmiPN0O9oE5nTxkROUmX1CxFFjkSVXmkkZSOalAxT0pJJPSkNn5NyKV0yjZyWSxtZydI1cyQldVm6Lpl6LpKcsCKlzUhxs+esZWS7GTrZPOQvc0C/yo5hHz1Q0zb6Qz6suwar3eOOgsBQPGYjK5m6lklb49KEaeT0ETs6K0FKO9mnsbUgBJGeSBmTmaRk6qOmbqWkE8bAatI7c7CZ25DjRsjfrwDdxpry0ID1A0bW0kdMp00aYP48IJIvTRvmSNoaF93hzo1uKPWxOqc4D7mbCB/e8KbQbrYHtxcEEVuOaNY6Dk5RAvnXFQiPrH+H6XF2FA/QfdgR2rFpKBQLQjNu+4al14YoAxS+DptxgP4I2A8Ap2hu62w7C8J2bKvMVhUKFfY5bA+xjavCQMiPvjyxiwPyq6tQPqDwf/laBq0AWwa8APSnsHldlRFxkB3fpIBQSNqyjbVwv5hJFIme57zoGTemdIV+u/TQvAAUGwuCH32DNuGLKkX9pg/rXpAS1cka6b0hD7qXeBctMca+vA1mlYzQR8D+CWjR727esC0NVVDaldZiu8VRVDemlhpTP25jRbrVNjYD7HsYpcrWl6y6rij9SunhdeuqKSGcLPOcnmLfxOP0qCOgHuq5x60JqDMMmsIBW5yHXTbh0a3InbUi5lR5DUrBbb8ugTxIhNM1EvMtdvLNZlqTWzW0EYbUiZ8zJ3W1Y93Dr3Do3IQJFW5tr0woujqE1GDllC5a1ZgarD4lD7oRYur+8ligMu1xUBFqBphilcwVYMk9iqX+mFtvFtB3gT5/47zvZXvR90RYoyp20z3ouwllgxhuITz1LZVNrHiRMM4OvkrPz9Bu9D8RsOQsFiMI1HcPCPLk8fmECMzBSdliRqoP1gNiiN7i6B85J/tWrb6iFVWlHmT7X1PHN8TOUYNK7IqGKuwcUwm7r7OvfQRpqwDT+fcqmFAC899lMKNbgdm/8R7dHd5FeFq3UGIja77JUcLRumveksXW9He4+7DCJb/vdjkrGF8CHjl0hc6762yDa2Y03mR/u1w98bbZS/b6R9+nRp31qE99xom81Be+w7k+kZWLl57e6tr9+7eW54vO59D1+KFVQ/yM/cZ1CZwfrmd9YTe509pf8WImw16IwxFIwClIwQRMwzT34QCHbAZt); True BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV01sG1sV9hmPxzfHcZzcOsnkNm0G07SJwWFmjFFJf+ImBfpDhEkFLRKincST2JXjCTNOlG5QAEEBVSCxKGoqWmi6iCKg0FKpiSiLCqTSVSVQqYoKldm8RaOX1yd1YelJTzOO45/m51Wv1bsLe3zu8fn57v2+o8F2Ao0gggRdcAZSMAEzAD8B+A3APACtd3Y5e3cvsP+0Er6RY+dQIM+GxbwPBXJrWnwsIE8uLfvRSy4/bBTf34de8rc/B8T/N6CXzC77xfdsy9Vlv/jDIPLksuP519sBO4CXLN5rEv/XgDz54CIgTy4+bEQ3+fUY8uRPfwAUyHmP+LwBXciTudsQUhvvp7se/TYgvxxOrOz4GbgX5wO/BO7l8CyQxdNz2u+0J4cWwHshvTAPP0+vwOJ8oJ84PUAclrgOOSarMVmW1UhMViJyTI1GZUVRZSUqK9GYcp/j89zTZtyD2/MgYsuhkVx6SsvpkmZZ6bGsnpS0SVMLERSQj6iyhRIGF6AJAwWhHjExmclIppYd0ys8dmFbHlowmDD1CemErmUkY1QaMMbHtWwy5EUPuiNRCz+LHXloR1blNZQeS+V0Y9LK6pYVqkMveiJKT8zCbmzPQxu2DmhWrlza2cnkmD6uZ3MVrnQXC2FDqB7xBfGip4uQp4k8BNA/aEzpUs6QxvWMrtM21or+goBITn5ZGpvUzCSzD/XGFXAC7Ay3E4FyvS4WLAhNGDisZ7Rz0qB21jClgcNWr4v2szh+nqnYFm4lQH2zHEGhy01u3AU7EHKyhc3hbcRNPS+8HHEzBx+5R7XYmiPN0O9oE5nTxkROUmX1CxFFjkSVXmkkZSOalAxT0pJJPSkNn5NyKV0yjZyWSxtZydI1cyQldVm6Lpl6LpKcsCKlzUhxs+esZWS7GTrZPOQvc0C/yo5hHz1Q0zb6Qz6suwar3eOOgsBQPGYjK5m6lklb49KEaeT0ETs6K0FKO9mnsbUgBJGeSBmTmaRk6qOmbqWkE8bAatI7c7CZ25DjRsjfrwDdxpry0ID1A0bW0kdMp00aYP48IJIvTRvmSNoaF93hzo1uKPWxOqc4D7mbCB/e8KbQbrYHtxcEEVuOaNY6Dk5RAvnXFQiPrH+H6XF2FA/QfdgR2rFpKBQLQjNu+4al14YoAxS+DptxgP4I2A8Ap2hu62w7C8J2bKvMVhUKFfY5bA+xjavCQMiPvjyxiwPyq6tQPqDwf/laBq0AWwa8APSnsHldlRFxkB3fpIBQSNqyjbVwv5hJFIme57zoGTemdIV+u/TQvAAUGwuCH32DNuGLKkX9pg/rXpAS1cka6b0hD7qXeBctMca+vA1mlYzQR8D+CWjR727esC0NVVDaldZiu8VRVDemlhpTP25jRbrVNjYD7HsYpcrWl6y6rij9SunhdeuqKSGcLPOcnmLfxOP0qCOgHuq5x60JqDMMmsIBW5yHXTbh0a3InbUi5lR5DUrBbb8ugTxIhNM1EvMtdvLNZlqTWzW0EYbUiZ8zJ3W1Y93Dr3Do3IQJFW5tr0woujqE1GDllC5a1ZgarD4lD7oRYur+8ligMu1xUBFqBphilcwVYMk9iqX+mFtvFtB3gT5/47zvZXvR90RYoyp20z3ouwllgxhuITz1LZVNrHiRMM4OvkrPz9Bu9D8RsOQsFiMI1HcPCPLk8fmECMzBSdliRqoP1gNiiN7i6B85J/tWrb6iFVWlHmT7X1PHN8TOUYNK7IqGKuwcUwm7r7OvfQRpqwDT+fcqmFAC899lMKNbgdm/8R7dHd5FeFq3UGIja77JUcLRumveksXW9He4+7DCJb/vdjkrGF8CHjl0hc6762yDa2Y03mR/u1w98bbZS/b6R9+nRp31qE99xom81Be+w7k+kZWLl57e6tr9+7eW54vO59D1+KFVQ/yM/cZ1CZwfrmd9YTe509pf8WImw16IwxFIwClIwQRMwzT34QCHbAZt).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Bear Bruscitti (cooked; the recipe drops in Winterspring; about 14 silver); Potion: Major Spellblasting Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Elixir of Holy Power (made by alchemists; about 45 silver), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), R.O.I.D.S. (a Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages)); Dragonbreath Chili; Main hand: Shadow Oil (about 27 silver). (Prices: on one realm's Alliance auction house, November 2026.) Bear Bruscitti or Smoked Desert Dumplings (the same food); The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food. Not in Forever today: Elemental Sharpening Stone (-1.1% / -1.2%).

**Notes on the lists:**

- True BiS: Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.4% less.
- True Pre-BiS: Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.4% less.

## Other builds of this spec

- [Retribution — Raid (16/4/31)](../research/raid/builds/retribution-open-raid.md) (16/4/31, 936 DPS in a full raid) — [open the talent tree](https://talentsforever.com/paladin/60/0502510021-4-14232021201301351-12)
- [Retribution — Raid (9/14/28)](../research/raid/builds/retribution-ml-raid.md) (9/14/28, 788 DPS in a full raid) — [open the talent tree](https://talentsforever.com/paladin/60/05013-053020004-1523330100130033-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

