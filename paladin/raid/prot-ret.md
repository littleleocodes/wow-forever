# Prot-Ret Paladin — Raid (group)

[Paladin](../README.md) > [Raid (group)](README.md) > Prot-Ret

*Retribution's melee talents with Protection's Seal of Fury, Swift Judgement and Toughness: a melee split short of 30 Retribution points.* (a hybrid: Protection/Retribution).

**[Prot-Ret — Raid](../research/raid/builds/prot-ret-ml-raid.md)** (10/12/29) — [open the talent tree](https://talentsforever.com/paladin/60/05005-532001001-0523312100130134-12)

**Points with no effect on a boss:** **Redoubt** (3) is a tier point for **Templar's Bulwark**; **Repentance** (1; on trash: puts the enemy target in a state of meditation, incapacitating them for up to 6 sec) is a tier point for **Champion of the Light**; **Unyielding Faith** (2) is a tier point for **Vengeance**.

**Taken for raid utility:** **Toughness** (1) changes nothing the raid simulator measures: it is there for survival.

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds); it beat the hand-made build (Retribution — Seal of Command), which stays below as the alternative. A model of the beta, to check at launch.

## How to play

**Keep up all fight:** **Seal of Command**.

**Talents with no line below:** **Templar's Bulwark**: a defensive for emergencies, so it has no line.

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

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Holy | 10 | Divine Strength 5, Improved Seals 5 |
| Protection | 12 | Divine Intellect 5, Redoubt 3 (tier point: needed to reach Templar's Bulwark), Precision 2, Templar's Bulwark 1, Toughness 1 |
| Retribution | 29 | Benediction 5, Improved Judgement 2, Conviction 3, Sanctified Judgement 3, Vindication 1, Seal of Command 1, Sacred Arbiter 1, Two-Handed Weapon Specialization 3, Vengeance 3, Champion of the Light 4, Unyielding Faith 2 (tier point: needed to reach Vengeance), Repentance 1 (tier point: needed to reach Champion of the Light) |

A talent marked as a tier point measures nothing in the simulator's raid fight; the build holds it for the tier it opens (or the talent it is needed for).

## The numbers

**How this pick was checked:** a full search on 2026-11-13, under the simulator and rotation of that date; none yet in the current setup (since 2026-11-24): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 816 |

> Note: Retribution's equal-tier set (raidsim/gear_opt.py, 2026-09-30) is caster gear: the simulator's stat weights value spell damage more than Strength for this spec, and the set leans on Forever launch items (Leafre's Ring of Precise Spell Power, +100 spell damage). In a full raid it also gains from both the physical and the spell buffs, and in Forever Curse of the Elements covers Holy (beta tooltip: 'Magic damage taken'). Check the launch items' availability before trusting the full-raid number.

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 717; True Pre-BiS 816 (+13.8% over Easy Pre-BiS); True BiS 816 (+13.8% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.8.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Heartflame Gauntlets](https://www.wowhead.com/forever/item=280028) | Cinder, The Shaper's Terrace, about 50% a run | - |
| Waist | [Highlander's Lamellar Girdle](https://www.wowhead.com/forever/item=20042) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498) | Goraluk Anvilcrack, Blackrock Spire, about 24% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
| Main hand | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Libram of Truth](https://www.wowhead.com/forever/item=22400) | Magmus, Blackrock Depths, about 16% a run | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Truestrike Shoulders](https://www.wowhead.com/forever/item=12927) | Pyroguard Emberseer, Blackrock Spire, about 19% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Tombstone Breastplate](https://www.wowhead.com/forever/item=13944) | Darkmaster Gandling, Scholomance, about 12% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Heartflame Gauntlets](https://www.wowhead.com/forever/item=280028) | Cinder, The Shaper's Terrace, about 50% a run | - |
| Waist | [Defiler's Lamellar Girdle](https://www.wowhead.com/forever/item=20177) **PvP** (Horde; Alliance: [Highlander's Lamellar Girdle](https://www.wowhead.com/forever/item=20042), the same stats) | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Handcrafted Mastersmith Leggings](https://www.wowhead.com/forever/item=13498) | Goraluk Anvilcrack, Blackrock Spire, about 24% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967) | Kirtonos the Herald, Scholomance, about 18% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Blackstone Ring](https://www.wowhead.com/forever/item=17713) | Princess Theradras, Maraudon, about 45% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward, Azshara (Alliance) | - |
| Main hand | [Blackhand Doomsaw](https://www.wowhead.com/forever/item=12583) | Warchief Rend Blackhand, Blackrock Spire, about 16% a run | [Enchant 2H Weapon - Agility](https://www.wowhead.com/forever/spell=27836) (needs Essence of Air x4; Timbermaw Hold, Friendly) |
| Ranged/relic | [Libram of Truth](https://www.wowhead.com/forever/item=22400) | Magmus, Blackrock Depths, about 16% a run | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.0.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or sold by Kelm Hargunth (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) | Lord Alexei Barov, Scholomance, about 2.9% a run | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop); otherwise The Blackrock Slicer, about 0.7% less)* | auction house, about 280 gold | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*
*Currency: 75 Tarnished Undermine Reals.*

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Soulforge Bracers](https://www.wowhead.com/forever/item=226970) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) | Lord Alexei Barov, Scholomance, about 2.9% a run | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop); otherwise The Blackrock Slicer, about 0.7% less)* | auction house, about 280 gold | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Soulforge Armor (2pc), Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*
*Currency: 75 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open now (today only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, open on 2026-12-09); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.0.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or sold by Kelm Hargunth (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) | Lord Alexei Barov, Scholomance, about 2.9% a run | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [Destiny](https://www.wowhead.com/forever/item=647) *(an epic only the auction house sells (a world drop); otherwise The Blackrock Slicer, about 0.7% less)* | auction house, about 280 gold | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*
*Currency: 125 Tarnished Undermine Reals.*

**True BiS without PvP rewards** (the set most players can wear now):

This set also differs from True Pre-BiS outside the raid slots, in Wrist (Battleborn Armbraces), Main hand (The Blackrock Slicer): the raid item (Finger) breaks True Pre-BiS's Soulforge Armor (2pc), so the set is chosen again around them.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Soulforge Spaulders](https://www.wowhead.com/forever/item=226969) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Timbermaw Tunic](https://www.wowhead.com/forever/item=252484) | crafted, Leatherworking | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Bloodmail Gauntlets](https://www.wowhead.com/forever/item=14615) | Doctor Theolen Krastinov, Scholomance, about 2.8% a run | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Bloodmail Belt](https://www.wowhead.com/forever/item=14614) | Lord Alexei Barov, Scholomance, about 2.9% a run | - |
| Legs | [Titanic Leggings](https://www.wowhead.com/forever/item=22385) | crafted, Blacksmithing | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Dragonslayer's Signet](https://www.wowhead.com/forever/item=18403) *(a raid reward, from 2026-12-09; otherwise [Channeler's Ring](https://www.wowhead.com/forever/item=272406), about 0.5% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house, about 69 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: Bloodmail Regalia (2pc), Bloodmail Regalia (3pc).*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV11sE1cW9hmPxzfHMU4uTjK5BJj1Eki86+x4TFZs+IlJ2F1+Nlpv0BYqVYVJPImNbE+YcaLwUqWVWihFpepLBUW0BaRG6Q8FXiAqL6iVKK9FaYVKhfzUh6KmVEKVX1rNOI5/yE9RQb0P4+tzz5x7znfv9x0NthCoAxEkaIODkIARmAA4BvAuwCQArbVXOWt1E7DbTYSv49hhFMgHA2LOgwK5Mi6+HUUn+SWOAjmTEH/ajAL5OSU+BBTIMU38cTPy5JvX6pEnt85Ytulk4cWTafFEFHly6TggTz57w3pe+th63p/1oUDeHxBn/OhAnkxchIBSdzPZNvOeT344EJtdfRyc1yZ9bwL3cOA0kGsHzqsfqne2T4H7RHJqEl5PzsK1SV8PsXOHKExzktwpy52hzogiy2FZDofkTiUSCSvWPCKHIxtvcnyOu9uAG3BVDkRs3D6YTY6pWU1STTM5nNHikjpqqAGCAvIhRTZRQv8U1KMvL9QixkZTKclQM8Namcc6bM5BI/pjhjYi7dXUlKQPSb16Oq1m4gE3utAZipj4V1ybgxZkFV79yeFEVtNHzYxmmoEadKMrFO7oNLEdW3LQjE29qpktpXZoND6spbVMtsyVrmMBXBGoRXxA3OhqI+RuLAc+9PbpY5qU1aW0ltI02sya0JsXEMm+f0nDo6oRZwLy5OJZsAOsCbYQgXJdDubPC/Xo26Gl1CNSn3pIN6TeHWaXg/awKG5kCjYHmwhQz2mOoNDmJBevgxUIOdnEhuBK4qSuB26OOJmNj9yhmGzekabo8+pI6oA+kpUUWfl7KCyHIuEuaTBhIRqXdENS43EtLg0ckbIJTTL0rJpN6hnJ1FRjMCG1mZomGVo2FB8xQ8XFUGGx45CpZ9oZ2ru5yKfngf6H7cZuurWqbPQGPFhzDuaqx9V5gaG420JWMjQ1lTTT0oihZ7VBKzorQkpb2Z+xKS/4ke5N6KOpuGRoQ4ZmJqS9eu/cplfPw1Ju/bYbIZ+fBbqS1edgBdb26hlTGzTsMqmPeXOASP45rhuDSTMtOoOti91Q6mE1dnIucj0W3LHoTaHtbAOuygsiNu5UzQUc7KQEcvssBAcXvsN0D9uFW+lmXBtYvWQoFPNCA678v6lVhygBFLwAS3GAvgzsJcAxml1+tzV5YRU2l+9WEQrD7G/YEmCLZ4W+gBc9OWIlB+Std6B0QMFv+WoGzQK7D3gC6KuwdF7lEbGP7VkigUBAWraM+XAnJ2IFouc4N7rS+pgWps8VJw1TQLEuL3jR02cRvqBS1Gt4sOYBKVKdzJPeHXChc5p30CJjrMu7wqiQEToD7EtAkx5eumBLGiqgtDKtxnaZo6gsTCkWpvzewgp0qy5sAtgLGKHh5S9ZZV4R+u/i5HHzqkohGC/xnO5nz+AeussWUBd13eDmBdRuBvVBnyXOAw6L8OgMy63VImZneQ6KwS2/NoHcigWTVRLzLNv3ZHeal1slsBiG1I6fNUY1Ze2Ch1/m0LoEE8rcmh/pUHSuCSn+8i5dsCqdir/ylFzoROhUtpTaApVph42KUNXAwmbRXAaW3BE2lVe4hXoB/QHo90+c911sE3ruCPNUxXa6AT2XoWQQg42Ep57pkokVLhJG2bZH6fkX2o7eOwIWncVCBIF6bgBBnnx9NCYCs3EKL9MjlVsLAdFPr3D0E87efblSH9GKilS3sS2PqeOLYmerQTl2BUMFdrapiN3/2H9/g7SVgWm/PQcmFMH8qgRmZDkwexZfo+uD6whPa6aKbGQNlzlKOFpzzl20WJr+HXcTZrn4i06HPfzRaeCRQ0fgqLPGMjgmhqL11q/D0RFtPn3KGl90/2nIHjPdyj1O5KXu4FXO8YeMbLQ4e6pj/UdPbZ9/2M/+C9Htc4boQetT6xTYfxz3uoNOcrWpp+yLTIZNEIWdEIP9kIARGIdx7tcBAGiXA4k=); True Pre-BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV11sFFUU3jO7O3t7ttttL9t2eikwrhTa1a2zs9Rg+enSovJj41qiYGKEaXfaXbLdqTPbpryYqlHUEE184C8GhfLQNAoKmkAjL0QT5FWDQIKS9cUHiAUTHjYxMTPb7f7QH4kQ78Ps3XPPnHvOd+/3nQw2EqgGAURohj0QhyEYA3gf4HOACQBaaa1y5upaYNfqiaOaYyPIk5u9QsaNPDk7Klzl0UGO3PYgTz6NC3+tQxf5/huv8HsVukj2MAh31iFPDunCOz60k4M6usidU5B7+7Au/FaFDvL3QUAHOX7afH59ynxeOwjIk/1O4VYV2tBBxr8Fv1x9KdF85bhXutcbnV72IdjPT3g/Ae5e71Eg53ePK18o1zdNgutAYnICPkpMw/kJbyexCoAITHGi1CZJbcG2sCxJIUkKBaU2ORwOyeY8LIXCay5xjgx3oxZX49IMCFi3qS+dGFHSqqgYRmIgpcZEZVhX/AR5dARlyUARfZNQg94sX4kYHU4mRV1JDahFHiuxIQN16Ivq6pC4Q1WSotYvdmmDg0oq5nehE+3BsIFP4ooMNCIr8epJDMTTqjZspFTD8FegC53BUGubgS3YmIEGrO9SjHQhtb3DsQF1UE2li1zpSubHKn8l4l3iQmczITeiGfCip1sbUcW0Jg6qSVWlDawePVkekex8ThwYVvQYM4/09DGwAiwPNBKecu025svyNejdrCaVfWK3slfTxa7NRruNdrIIrmEyNgTqCVD3UY4g32wnpy+AGQg5ycDawBJip867Lo7YmYWP1CobbNaRJunrylBytzaUFmVJfjoYkoLhULvYFzcRjYmaLiqxmBoTe/eJ6bgq6lpaSSe0lGioit4XF5sNVRV1NR2MDRnB/GIwt9i619BSLQyt3Zzku3GgL7Bt2EE3lJWNHr8bK07ATPW4LMszFLaZyIq6qiQTxqA4pGtptc+MzvKQ0ib2ONZneR/SHXFtOBkTdbVfV424uEPrmtn03Dgs5NZjuRHywzGgS1hNBqqwsktLGWqfbpVJvcyTAUTy7Kim9yWMQcEeaJrvhlI3q7CSc5IL0cDmeW8KbWGrcWmWF7Bui2LM4WAlxZOfj0Ggb+47TLezrbiBrsMV/mULhkIhy9fikpcNtTxEAaDASViIA/RdYG8DjtD04rstz/JLsaF4t5JQGGJPYaOfzZ8Vev0edGeImRyQQ59B4YACvzrKGTQN7DbgAaAfwMJ5FUfEbrZ9gQT8fnHRMmbDfTwWzRE9w7nQOaiNqCH6Wn5SOwkUq7O8B93dJuFzKkU9uhsr7pI81cks6V1+J9qnHDaaZ4x5eav0EhmhV4D9BGjQNxYu2JSGEijNTMuxXeQoSguT84XJ/7WwHN3KCxsD9iaGaWjxS1aaV5g+n588aF5lKQRiBZ7TXewV3E63WgLqpM6L3KyAWs2gJuA1xbnXZhIe7SGpqVzErCxPQD646dfMk8vRQKJMYl5lOx/uTrNyK/vnw5Ba8dP6sCqvmPPwixyaFmBCkVvDfR2KzjQh2VfcpXNWuU32lZ6SE+0IbfL6QlugEm21UOHLGljIyJuLwJJaQ4b8HjdXL6B/Ar310Hnfztai+zo/S1VsoavRfQYKBiFQRxzUPVUwsdxFwgjbeD89n6At6LnOY95ZyEXgqfsiEHSQq/ujAjALp9AiPVK+PBcQPfQsR7/irN0XK/U+rShJdSNb/4A6Pi92lhoUY5czlGBnmfLYvcRe/BfSVgSm9fYMmJAH85cCmOHFwOycf42uCqwkDloxmWcjqz3DUcLRihOuvMXU9D+4SzDNxd6y26zhi0yBAzm0+ffbK0yDbaw/UmP+2mytkYajR8zxY8dj/da40iHf5ASH2BE4x9n+l5GO5GePdKz68pHt84z17DkZ2TRjiOwxv7eOgPXHdrMjYCfn6juLPsskWAsR2AJR2AVxGIJRGOX+GQD6BATk); True BiS: [full raid](https://wowsims.com/forever/paladin/retribution/#eJzEV11sFFUU3jO7O3t7ttttL9t2eikwrhTa1a2zs9Rg+enSovJj41qiYGKEaXfaXbLdqTPbpryYqlHUEE184C8GhfLQNAoKmkAjL0QT5FWDQIKS9cUHiAUTHjYxMTPb7f7QH4kQ78Ps3XPPnHvOd+/3nQw2EqgGAURohj0QhyEYA3gf4HOACQBaaa1y5upaYNfqiaOaYyPIk5u9QsaNPDk7Klzl0UGO3PYgTz6NC3+tQxf5/huv8HsVukj2MAh31iFPDunCOz60k4M6usidU5B7+7Au/FaFDvL3QUAHOX7afH59ynxeOwjIk/1O4VYV2tBBxr8Fv1x9KdF85bhXutcbnV72IdjPT3g/Ae5e71Eg53ePK18o1zdNgutAYnICPkpMw/kJbyexCoAITHGi1CZJbcG2sCxJIUkKBaU2ORwOyeY8LIXCay5xjgx3oxZX49IMCFi3qS+dGFHSqqgYRmIgpcZEZVhX/AR5dARlyUARfZNQg94sX4kYHU4mRV1JDahFHiuxIQN16Ivq6pC4Q1WSotYvdmmDg0oq5nehE+3BsIFP4ooMNCIr8epJDMTTqjZspFTD8FegC53BUGubgS3YmIEGrO9SjHQhtb3DsQF1UE2li1zpSubHKn8l4l3iQmczITeiGfCip1sbUcW0Jg6qSVWlDawePVkekex8ThwYVvQYM4/09DGwAiwPNBKecu025svyNejdrCaVfWK3slfTxa7NRruNdrIIrmEyNgTqCVD3UY4g32wnpy+AGQg5ycDawBJip867Lo7YmYWP1CobbNaRJunrylBytzaUFmVJfjoYkoLhULvYFzcRjYmaLiqxmBoTe/eJ6bgq6lpaSSe0lGioit4XF5sNVRV1NR2MDRnB/GIwt9i619BSLQyt3Zzku3GgL7Bt2EE3lJWNHr8bK07ATPW4LMszFLaZyIq6qiQTxqA4pGtptc+MzvKQ0ib2ONZneR/SHXFtOBkTdbVfV424uEPrmtn03Dgs5NZjuRHywzGgS1hNBqqwsktLGWqfbpVJvcyTAUTy7Kim9yWMQcEeaJrvhlI3q7CSc5IL0cDmeW8KbWGrcWmWF7Bui2LM4WAlxZOfj0Ggb+47TLezrbiBrsMV/mULhkIhy9fikpcNtTxEAaDASViIA/RdYG8DjtD04rstz/JLsaF4t5JQGGJPYaOfzZ8Vev0edGeImRyQQ59B4YACvzrKGTQN7DbgAaAfwMJ5FUfEbrZ9gQT8fnHRMmbDfTwWzRE9w7nQOaiNqCH6Wn5SOwkUq7O8B93dJuFzKkU9uhsr7pI81cks6V1+J9qnHDaaZ4x5eav0EhmhV4D9BGjQNxYu2JSGEijNTMuxXeQoSguT84XJ/7WwHN3KCxsD9iaGaWjxS1aaV5g+n588aF5lKQRiBZ7TXewV3E63WgLqpM6L3KyAWs2gJuA1xbnXZhIe7SGpqVzErCxPQD646dfMk8vRQKJMYl5lOx/uTrNyK/vnw5Ba8dP6sCqvmPPwixyaFmBCkVvDfR2KzjQh2VfcpXNWuU32lZ6SE+0IbfL6QlugEm21UOHLGljIyJuLwJJaQ4b8HjdXL6B/Ar310Hnfztai+zo/S1VsoavRfQYKBiFQRxzUPVUwsdxFwgjbeD89n6At6LnOY95ZyEXgqfsiEHSQq/ujAjALp9AiPVK+PBcQPfQsR7/irN0XK/U+rShJdSNb/4A6Pi92lhoUY5czlGBnmfLYvcRe/BfSVgSm9fYMmJAH85cCmOHFwOycf42uCqwkDloxmWcjqz3DUcLRihOuvMXU9D+4SzDNxd6y26zhi0yBAzm0+ffbK0yDbaw/UmP+2mytkYajR8zxY8dj/da40iHf5ASH2BE4x9n+l5GO5GePdKz68pHt84z17DkZ2TRjiOwxv7eOgPXHdrMjYCfn6juLPsskWAsR2AJR2AVxGIJRGOX+GQD6BATk).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Bear Bruscitti (cooked; the recipe drops in Winterspring; about 14 silver); Potion: Major Spellblasting Potion (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Elixir of Holy Power (made by alchemists; about 45 silver), Greater Arcane Elixir (made by alchemists; about 1 gold); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), R.O.I.D.S. (a Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages)); Dragonbreath Chili; Main hand: Shadow Oil (about 27 silver). (Prices: on one realm's Alliance auction house, November 2026.) Bear Bruscitti or Smoked Desert Dumplings (the same food); The potion in a raid with mana support; solo or short of mana keep a mana potion; Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food. Not in Forever today: Elemental Sharpening Stone (-1.1% / -1.2%).

**Notes on the lists:**

- Easy Pre-BiS, Horde: Defiler's Lamellar Girdle (PvP: Arathi Basin, Honored), or Omokk's Girth Restrainer without PvP, about 0.6% less.
- True BiS: Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.7% less.
- True Pre-BiS: Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.7% less.

## Other builds of this spec

- [Retribution — Seal of Command](../research/raid/builds/ret-full-buffs-raid.md) (8/15/28, 792 DPS in a full raid) — [open the talent tree](https://talentsforever.com/paladin/60/05003-053020005-1523330100130033-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-01 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.70753; spell numbers: client 1.60.1.70938; raid numbers: the official wowsims/forever simulator at 03b1a2c (client 1.60.1.71037)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. Checked again when the raids of 2026-12-09 open. Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 03b1a2c1e with game client data 1.60.1.71037 (2026-11-24); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a neutral target type (bonuses against a creature type are not counted); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. The live game is newer (client 1.60.1.71139, 2026-11-25): server hotfixes through 2026-11-25 are listed under "Changed in the game since this page's data".*

