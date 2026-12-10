# Elemental-Enhancement Shaman — Raid (group)

[Shaman](../README.md) > [Raid (group)](README.md) > Elemental-Enhancement

*A melee shaman: Enhancement's Stormstrike and Flurry with Elemental's shock and Fire Nova talents.* (a hybrid: Elemental/Enhancement).

**[Elemental-Enhancement — Raid](../research/raid/builds/elemental-enhancement-ml-raid.md)** (17/29/5) — [open the talent tree](https://talentsforever.com/shaman/60/053303102-05303031005100224-05-12)

> 🔬 Derived build: found by this project's machine-learning search over every legal build of the spec in the community's raid simulator (raid BiS gear, then raced against the spec's builds). A model of the beta, to check at launch.

## How to play

**Before the pull, then keep up all fight:** **Windfury Totem**, **Strength of Earth Totem**, **Mana Spring Totem**, **Magma Totem**.

**Then press the first one that is ready**, top to bottom:

1. **Flame Shock**: keep it on the target
2. **Stormstrike**
3. **Lightning Bolt** when you have exactly 5 stacks of Maelstrom Weapon
4. **Earth Shock**
5. **Fire Nova**

Between these, your white swings do the rest.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

This hybrid is a melee shaman: Enhancement's **Stormstrike**, **Flurry** and **Maelstrom Weapon** with Elemental's **Elemental Devastation**, **Call of Flame** and **Trial by Fire**. It plays the Enhancement raid list: **Flame Shock**, **Stormstrike**, an instant **Lightning Bolt** at 5 **Maelstrom Weapon** stacks, **Earth Shock** and **Fire Nova** between your swings, which with **Windfury Weapon** do the most damage; **Windfury Totem**, **Strength of Earth Totem**, **Mana Spring Totem** and **Magma Totem** down. 998 DPS in a full raid.

**Why it works**

- Before the pull, drop **Windfury Totem**, **Strength of Earth Totem** and **Mana Spring Totem**; the list recasts each of them, and **Magma Totem**, when it has 2 seconds left. **Windfury Totem**: since Blizzard's change of 2026-11-10 it works together with your own **Windfury Weapon**, for you and for your party's melee.
- **Stormstrike** is your main button: 8% of your base mana, a hit for 100% of your weapon damage and 20% more on your next **Lightning Bolt**, **Chain Lightning** or **Earth Shock**; with **Improved Stormstrike** each one keeps half your mana regeneration going while you cast for 15 seconds.
- **Flame Shock** whenever the burn is off the target, **Earth Shock** on every other free shock. Your Elemental points shape them: 3 points in **Reverberation** bring the shared cooldown to 5.4 seconds, **Concussion** adds 5% to **Earth Shock** and your bolts, **Shamanistic Focus** makes them 45% cheaper, and **Call of Flame** adds 15% to **Flame Shock**, **Fire Nova** and your Fire totems.
- **Lightning Bolt** only at 5 stacks of **Maelstrom Weapon**, when it is instant and free. This build takes 4 of the 5 points, so the stacks come a little slower than in the Enhancement build.
- **Magma Totem** is your Fire totem from the pull (one Fire totem at a time): it burns everything within 8 yards for 73 Fire damage every 2 seconds, and **Trial by Fire** stretches it to 40 seconds, so about 5 a fight. The list drops it again when it has 2 seconds left.
- **Fire Nova** last: it erupts around your Fire totem, so keep the totem within 10 yards of the boss. **Trial by Fire** makes it 20% stronger on a 6-second cooldown; adding Fire Nova to the Enhancement list measured about 7% more damage in the rotation search.
- **Elemental Devastation** turns every spell crit into 9% more melee crit chance for 10 seconds, which feeds **Flurry**: another reason to keep a shock going between swings. The five Restoration points are **Tidal Focus**: 5% more chance to hit.
- Put **Windfury Weapon** on your weapon with a sharpening stone or Shadow Oil on top: in Forever an imbue and a stone or oil stack, and **Elemental Weapons** makes the Windfury attacks 40% stronger. Keep it on: the re-tune of 2026-11-17 measured **Rockbiter Weapon** about 10% worse in a full raid.

**Caveats**

- No **Rage of the Farseer** in this build: use your trinkets at the pull; your potion is a mana potion, for when your mana runs low.
- Mana: **Improved Stormstrike** and **Shamanistic Focus** pay for the shocks; with only your own buffs the simulator's build still runs short for part of a 3-minute fight. Use a mana potion when low, and do not hold shocks back.
- Several targets: **Magma Totem** and **Fire Nova** hit every enemy within 8 and 10 yards of your Fire totem. You can have only one Fire totem out; **Totemic Call** brings it to you, with your other totems.
- For a **Lightning Bolt** caster, play Elemental: this split is a melee build.
- The page's full-raid number counts a party **Windfury Totem**: since Blizzard's change of 2026-11-10 it works together with your own **Windfury Weapon**.

**When to change it**

- In the last 10 seconds, skip **Flame Shock** (its burn would not finish) and use **Earth Shock**.
- In a party of warriors and rogues, your **Windfury Totem** serves them too: keep it down rather than another Air totem.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Elemental | 17 | Concussion 5, Elemental Devastation 3, Reverberation 3, Call of Flame 3, Elemental Focus 1, Trial by Fire 2 |
| Enhancement | 29 | Thundering Strikes 5, Ancestral Knowledge 3, Mental Dexterity 3, Elemental Weapons 3, Shamanistic Focus 1, Flurry 5, Stormstrike 1, Mental Quickness 2, Improved Stormstrike 2, Maelstrom Weapon 4 |
| Restoration | 5 | Tidal Focus 5 |

## The numbers

**How this pick was checked:** a full search on 2026-11-17 (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

| Setting | DPS |
|---|---|
| Full raid, 3-minute fight (every raid buff and debuff: what this page ranks on) | 998 |

**Gear: the three lists** (each list's own set for this build, chosen in a full raid in the community simulator; each item opens its Wowhead page):

**This build in each list's set** (the page setting, 10,000 fights on two seeds; True Pre-BiS is the number at the top of the page): Easy Pre-BiS 897; True Pre-BiS 998 (+11.3% over Easy Pre-BiS); True BiS 992 (+10.5% over Easy Pre-BiS), 0.6% below True Pre-BiS (both sets were chosen on the earlier simulator version, 03b1a2c, and measured again on the current one, which moved them unevenly; they are made again with the raids' loot).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 60.8.

This list's best set holds items only one faction can use, so it is shown as the set each faction can wear.

**Alliance**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Eye of Rend](https://www.wowhead.com/forever/item=12587) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Magister's Mantle](https://www.wowhead.com/forever/item=16689) | Ras Frostwhisper, Scholomance, about 18% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496) | Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Magister's Robes](https://www.wowhead.com/forever/item=16688) | General Drakkisath, Blackrock Spire, about 10% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) | quest: The Darkreaver Menace | - |
| Waist | [Highlander's Lizardhide Girdle](https://www.wowhead.com/forever/item=20046) **PvP** | battleground (The League of Arathor, Honored), The League of Arathor reputation | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687) | Baron Rivendare, Stratholme, about 11% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345) | Baron Rivendare, Stratholme, about 14% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | quest: Your Final Reward | - |
| Main hand | [Malown's Slam](https://www.wowhead.com/forever/item=13393) | Postmaster Malown, Stratholme, about 17% a run | [Enchant 2H Weapon - Lesser Strength](https://www.wowhead.com/forever/item=249513) |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395) | Magmus, Blackrock Depths, about 19% a run | - |

*Hit: melee (main hand) 8.4% of 8%; spells 8.4% (cap 17%).*
*Set bonuses on: Magister's Regalia (3pc).*
*Set bonus not simulated: Magister's Regalia (2 pieces): +8 All Resistances.*

**Horde**

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Skyfury Helm](https://www.wowhead.com/forever/item=20134) | quest: The Darkreaver Menace | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) (needs Pyrite x4, Rosecap x4) |
| Shoulders | [Magister's Mantle](https://www.wowhead.com/forever/item=16689) | Ras Frostwhisper, Scholomance, about 18% a run | - |
| Back | [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496) | Guard Slip'kik, Dire Maul, about 7.8% a run; Guard Mol'dar (5.4%) drops it too | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Magister's Robes](https://www.wowhead.com/forever/item=16688) | General Drakkisath, Blackrock Spire, about 10% a run | [Enchant Chest - Lesser Intellect](https://www.wowhead.com/forever/item=6346) |
| Wrist | [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) | Guard Slip'kik, Dire Maul, about 5.9% a run; Guard Mol'dar (3.5%) drops it too | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Skyfury Gauntlets](https://www.wowhead.com/forever/item=20133) | quest: The Darkreaver Menace | - |
| Waist | [Defiler's Lizardhide Girdle](https://www.wowhead.com/forever/item=20171) **PvP** | battleground (The Defilers, Honored), The Defilers reputation | - |
| Legs | [Magister's Leggings](https://www.wowhead.com/forever/item=16687) | Baron Rivendare, Stratholme, about 11% a run | [Lesser Arcane Amalgamation (+8 Strength)](https://www.wowhead.com/forever/item=11645) |
| Feet | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) | War Master Voone, Blackrock Spire, about 15% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Finger | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314) | Alzzin the Wildshaper, Dire Maul, about 18% a run | - |
| Trinket | [Hand of Justice](https://www.wowhead.com/forever/item=11815) | Emperor Dagran Thaurissan, Blackrock Depths, about 16% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Main hand | [Malown's Slam](https://www.wowhead.com/forever/item=13393) | Postmaster Malown, Stratholme, about 17% a run | [Enchant 2H Weapon - Lesser Strength](https://www.wowhead.com/forever/item=249513) |
| Ranged/relic | [Totem of Rage](https://www.wowhead.com/forever/item=22395) | Magmus, Blackrock Depths, about 19% a run | - |

*Hit: melee (main hand) 8.9% of 8%; spells 8.9% (cap 17%).*
*Set bonuses on: Magister's Regalia (3pc).*
*Set bonus not simulated: Magister's Regalia (2 pieces): +8 All Resistances.*

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.1.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Spaulders of The Five Thunders](https://www.wowhead.com/forever/item=227019) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Cord of The Five Thunders](https://www.wowhead.com/forever/item=227008) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 150 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.4% DPS on the same fights, measured on 2026-11-30 with the simulator of that date): Feet: [Premier Centurion's Mail Boots](https://www.wowhead.com/forever/item=273336) (Horde only; Alliance: [Premier Knight-Champion's Scalemail Boots](https://www.wowhead.com/forever/item=274198)) in place of [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023); Main hand: [Premier High Warlord's Destroyer](https://www.wowhead.com/forever/item=272682) (Horde only; Alliance: [Premier Grand Marshal's Demolisher](https://www.wowhead.com/forever/item=272858)) in place of [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285).

**True Pre-BiS without PvP rewards** (the set most players can wear now):

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Mark of Fordring](https://www.wowhead.com/forever/item=15411) | quest: In Dreams | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Spaulders of The Five Thunders](https://www.wowhead.com/forever/item=227019) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Belt of the Archmage](https://www.wowhead.com/forever/item=18405) | crafted, Tailoring | - |
| Legs | [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Bloodmail Boots](https://www.wowhead.com/forever/item=14616) | Lord Alexei Barov, Scholomance, about 2.6% a run; Doctor Theolen Krastinov (2.1%) drops it too | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) | Darkmaster Gandling, Scholomance, about 11% a run | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc).*
*Currency: 150 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 62.2.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Spaulders of The Five Thunders](https://www.wowhead.com/forever/item=227019) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Cord of The Five Thunders](https://www.wowhead.com/forever/item=227008) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Spiritcaller Leggings](https://www.wowhead.com/forever/item=273932) *(a raid reward, from 2026-12-09; otherwise [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606), about 0.2% less)* | a raid of 2026-12-09, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: melee (main hand) 9% of 8%; spells 9% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 150 Tarnished Undermine Reals.*

**If you have the honor rank** (rank gear is not in the set above; with it allowed, +1.9% DPS on the same fights, measured on 2026-11-30 with the simulator of that date): Main hand: [Premier High Warlord's Destroyer](https://www.wowhead.com/forever/item=272682) (Horde only; Alliance: [Premier Grand Marshal's Demolisher](https://www.wowhead.com/forever/item=272858)) in place of [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285).

**True BiS without PvP rewards** (the set most players can wear now):

It differs from True Pre-BiS in Finger (Elemental Focus Band, a summoned Abyssal lord's drop).

This set also differs from True Pre-BiS outside the raid slots, in Waist (Cord of The Five Thunders), Feet (Treads of The Five Thunders): the True BiS make chose them with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Black Dragonscale Helm](https://www.wowhead.com/forever/item=252605) | crafted, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Neck | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404) *(a raid reward, from 2026-12-09; otherwise [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403), about 0.4% less)* | Onyxia's Lair, quest: Celebrating Good Times (Alliance) or quest: For All To See (Horde) | [Enchant Necklace - Strength](https://www.wowhead.com/forever/item=249496) (needs Sulfuric Acid x4, Bauxite x4) |
| Shoulders | [Spaulders of The Five Thunders](https://www.wowhead.com/forever/item=227019) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Back | [Arcanoweave Cloak](https://www.wowhead.com/forever/item=272411) | Pix Xizzix, for Tarnished Undermine Reals | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Chain of The Five Thunders](https://www.wowhead.com/forever/item=227024) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Chest - Greater Stats](https://www.wowhead.com/forever/spell=19988) |
| Wrist | [Bands of The Five Thunders](https://www.wowhead.com/forever/item=227017) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Bracer - Greater Spellpower](https://www.wowhead.com/forever/spell=1220624) (needs Essence of Undeath x12, Purple Lotus x2) |
| Hands | [Fists of The Five Thunders](https://www.wowhead.com/forever/item=227022) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Gloves - Superior Strength](https://www.wowhead.com/forever/item=273623) (needs Essence of Earth x4) |
| Waist | [Cord of The Five Thunders](https://www.wowhead.com/forever/item=227008) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | - |
| Legs | [Spiritcaller Leggings](https://www.wowhead.com/forever/item=273932) *(a raid reward, from 2026-12-09; otherwise [Pristine Scorpid Leggings](https://www.wowhead.com/forever/item=252606), about 0.2% less)* | a raid of 2026-12-09, Leatherworking | [Arcanum of Rapidity](https://www.wowhead.com/forever/item=18329) |
| Feet | [Treads of The Five Thunders](https://www.wowhead.com/forever/item=227023) | Tier 0.5 chain, sold by Deliana (Alliance) or sold by Mokvar (Horde) | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Channeler's Ring](https://www.wowhead.com/forever/item=272406) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Elemental Focus Band](https://www.wowhead.com/forever/item=20682) *(a summoned Abyssal lord's drop: a group fight; otherwise [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433), about as good)* | Prince Skaldrenox, Silithus (a summoned Abyssal lord: wear the Twilight Trappings and the Ring of Lordship at a Greater Wind Stone; a group fight), about 30% a kill by Classic's counts | - |
| Trinket | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | Overlord Wyrmthalak, Blackrock Spire, about 15% a run | - |
| Trinket | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | quest (its turn-in comes from the auction house), quest: Darkmoon Elementals Deck | - |
| Main hand | [The Blackrock Slicer](https://www.wowhead.com/forever/item=13285) | Spirestone Battle Lord, Blackrock Spire, about 47% a run | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Ranged/relic | [Totem of the Storm](https://www.wowhead.com/forever/item=23199) | world drop: the auction house, about 70 gold | - |

*Hit: melee (main hand) 8% of 8%; spells 8% (cap 17%).*
*Set bonuses on: The Five Thunders (2pc), The Five Thunders (3pc), The Five Thunders (4pc), The Five Thunders (6pc).*
*Set bonus not simulated: The Five Thunders (5 pieces): an effect the simulator does not play*
*Currency: 150 Tarnished Undermine Reals.*

*2 of the 7 sets here are close calls: when made, the chosen set led the next one by less than 0.2%, inside the simulations' noise, so either is as good.*

**Open in the simulator** (the community's Forever simulator on the web, loaded with the gear, enchants, talents, rotation, consumables and buffs we simulate): Easy Pre-BiS: [full raid](https://wowsims.com/forever/shaman/enhancement/#eJzEVV9oW1UYv9+559775Uts0mPanh3nyCLVcDH1Jull0z30tirog6yNCr65Brf2gnbDFO2bay0oZerwrdWBs/MP4jqtINYHmX2qe5ApUsG9jMKwDgoVIYP5IucmrUnUF2Hse0ju+X2/78+P34FDexFSICEDOTgC43ACTgK8DvAewMcAIhFlmc4eBPVRDO2Uo14mBz88A3IjTjZ+MSXfCYjj5zNADl48DfKPQ+TgZzMgaxr59jTI3w8Rxw/OAHH8/l0NXpiJqh38+TzIU7r87AUgE2crutOSJm5tJ8nGH8blq2kyiOOfS5D1U2thbv1s0qtVhrfvngM2G74NrFZZAFx5dnH009FfBj+BxKnw2mLyWuHN8NfF5FWYDYcwEgEBfM32eX6p5JUKXjHv+SUv+vT8gucVi/15z19jcJmZG+ycQ/upizpu2nGKPV0NJ8YyTzw8PAcMWRbJJp4veVXqIlQ2cfzmhszGyCEr7/f5VUpTTDlk5UyslbMOWWTm+/9GOU7voKVm9NJIAy02o1d2uIUq9eyi11+R0Nij4FXFXWoPdbpJNAWrGJpC5gG/V3FiUoq9Sv0j6fUqi8xUrRKVJrN3UHwZsK5Ewo4mkVH76E63E7mw5kyGTCeIFau76toZ0MLQmtoZvI0xXW5nmG2MK2XBFXvIEAeUT33i/nZTKJElwvdBC/rt8fppWZ/wy1AbBuIBlaeU24EgzA0wtHKCwgZI6n4ynBh7/mjmqdEXx45OZsrHJ0cnw+MTolfdExVYrQUdlBg8/OguTZruG/CfPbpVekiQlbPw8kgKtBYyvReqglT9zvz0Goh+VaT7RC/FLnENrdyQJN1uBBFfjdxYidyIxvu6Q45w8yURV/Vr4ODSiEgoUkh2zsL5mnTXoXVFMaIO0yNiiLrdNNoidh31nNXpRtMSJZch0ViGpSwJ1ON2oSWsVabNpAWmB3HcKjfM2Cq3TmyVaf67zJaF/5fmYleT4QJ/5HWzN9kabLPnpk0jinRwE2x96xGyb5kxDRknjwWd+t8w+oI9C/M6vhvYfyyK9YHiJpM8M+BeZMZticlg5+uWxr3nb/mcB6Pf8rlgsAEER/QrMg/Rwbg64Jr4Vc9Q02PjwUEI4DEYhmdgHE7AFEzxvwYAo/H8TA==); True Pre-BiS: [full raid](https://wowsims.com/forever/shaman/enhancement/#eJzEVV1oHFUUnnPnzszZk/2Z3G6S22st25XoMrhxdjdDqz5kExX0QZqsCr7ZBNt0QNPiBgn4YIMFJfgDPgQSH/xJH8SfgpGKESwlT2kFXUSC2gdLJBiLixVhCwVB7uwmZld9EYrnYebe73z3nPPxXbi0D8EFCRnIwRE4DifhFMBLAG8BvAsg4lGW6ewhUO/H0HYd9Rw5+Pm5lPx1D9n48Yz81iaOX9QT5OAbNVf+fi85WKsn5I9JcvBiPSF/08iX9YR8IU0cL0TM880CDn5VT8gfksRxvuYSxz/mgTh+dFZ/v5sHsnFzUv6SJIM4vnkOsoG7FubW3075jYnRa7fOATsdvg6sMbEIuPLE0vgH498Pvwfxl8PNpdRm4dXwp6XUFTgdjmAkBMrwGdvvB6WSXyr4xbwflPxo6QcF3y8WB/N+sMagxswNdsahA9RDyRt2F8Ueq4ZTk5mH7xudA4Ysi2QTz5f8KvUQKi3//HWZjZFDVj4YCKqUpphyyMqZ2KhkHbLIzA/+hXKc3UZLu9FLYy20uBu9vM0tVKlvB736vITWHAW/Km5Re6nbS6Ep2IShKWQeDPoVJyal2KfU35J+v7LIdBsT0dFUNkFdy4BNJRK2NYmM2k97vG7kwpozGTKdIFas7qjrZEAbQ2vqZPAOxmylk2F2MC5XBFfsHkMcVAENiDs7TaF4lgjfAS3o54eau2W9w09CbRiIu1SeXC+JIMwNMLRygsIGSOp9JJyafOpo5tHxZyaPTmcqJ6bHp8MTU6Jf3RYdsNoPJCk+fPiBHZo0vVfgX2v0qvSIICtnYW3MBa2FTP/pqiDVvDPfvAhiUBXpDtFPsUtcQyvXJUmvF0F0rUZurERuRO0DXSFHuPWs6FLNa+Dg2TERV6SQ7JyFCw3prUP7iGJMHab7xQj1emm0Rewq6j6rs62iJUotQ7w1DHMtCdTn9aAlrFWmzaRFphtxrFdaZtQr7R3bZZr/LLNt4P+kudizy3CBX/Om2VtsDa6xJ2dNI4p0+QbY+tYjZF8zYxoyTh0rd+u/YQyU9y4u6Lg4dOBYFOtDxS0meWbIu8CM/yWmy9urmxq3f3jT+9wdfStnysMtoHxEvyQLEG2MK0OeiZ/2jex6cHw4BGV4EEbhcTgOJ2EGZvifAwAnjwE+); True BiS: [full raid](https://wowsims.com/forever/shaman/enhancement/#eJzEVV1oHFUUnnPnzs7Zk/2Z3G6S22st25XoMrhxdjdDqz5kEhX0QZqsCr7ZBNt0QNPiBumDYIMFJVQLPgQSH/xJH0RqwUDFCErJU1pBF5GgVrBEg7G4WBG2UBDkzm5idtUXoXgeZu79znfPOR/fhUt7EByQkIU8HIKjcBxOArwC8BbAuwAiEWWZzh4AdS6OMcdWL5CNn1xIy193kY0/ngH5dYw4flZPko1v1Bz5+/1kY62elD+kyMZL9aT8TSOf15PypQxxvBgxT3/nNCt8UU/K71PEca7mEMc/5oA4fnBef7+ZA4rhxqT8JUUGcXzzAuR8ZzXMr72d9hoTo9dvnwV2KnwdWGNiAXD5qcXxc+PfDr8HidPhxmJ6o/ha+NNi+iqcCkcwUgIBfMz2en657JWLXqng+WUvWnp+0fNKpcGC568yqDFznZ21aR/1UOpmrIviT1TDqcnsow+MzgJDlkOKES+UvSr1ECot/9MbMhcnm6yCP+BXKUNxZZOVN7FRydlkkVkY/AvlOLOFlneil8daaGknemWLW6xS3zZ67UUJrTmKXlXcpnZTt5tGU7AJQ1PI3O/3K05MSrFHqb8lvX5lkek0JqKj6VySupYAm0okbGkSWbWXdrndyIU1azJkOkGsVN1W18mANobW1MngHYyZSifD7GBcqQiu2H2G2K98GhB3d5pCiRwRvgNa0M+PNHdLeocfhtowEPeoAjluCkGY62Bo5QTFdZDU+1g4NfnM4ezj489NHp7OVo5Nj0+Hx6ZEv7ojOmC1H0hRYvjgQ9s0abqvwr/W6FWZEUFW3sLamANaC5nes1VBqnlnvnoZxKAq0V2in+KXuYaWb0iSbi+C6FqJ3FiO3Ija+7pCnnDzedGlmtfAxvNjIqFIIcXyFs43pLsG7SOKMXWQHhQj1OtmMCbi11D3WZlpFS1TegkSrWGYY0mgPrcHLWGtMG0mLTDdiGO90jKjXmnv2C7T/GeZbQP/J82lnh2GC/ySN83eZKtwnT09YxpRZIKbENO3HiF3xoxryDh5JOjWf8MYCHYvzOu4NLTvSBRrQ6VNJnl2yL3IjP8lpoOt1S2NO9+/5X3ujb6Vs8FwCwgO6adkHqKNcXXINfGjvpEdL44HByCAh2EUnoSjcBxOwAn+5wDVJgGA).

**Consumables:** Flask: Flask of Supreme Power (made by alchemists (recipe from Scholomance or Pix Xizzix); about 21 gold); Food: Bear Bruscitti (cooked; the recipe drops in Winterspring; about 14 silver); Potion: Major Mana Potion (made by alchemists; about 1 gold); Conjured: Demonic Rune (binds when picked up: dropped by satyrs and demons, best at the Jadefire camps in Felwood; Classic's drop, not checked in Forever); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Greater Mageblood Elixir (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold), Elixir of Fire Power (made by alchemists; about 60 copper), Greater Arcane Elixir (made by alchemists; about 1 gold), Elixir of Nature Power (made by alchemists; the recipe needs Honored with the Azeroth Commerce Authority (Alliance) or Durotar Supply and Logistics (Horde); about 1 gold); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), R.O.I.D.S. (a Blasted Lands turn-in (the quests Snickerfang Jowls and Rage of Ages)); Dragonbreath Chili; Main hand: Windfury Weapon (your imbue) with Shadow Oil (about 27 silver) on top. (Prices: on one realm's Alliance auction house, November 2026.) Bear Bruscitti or Smoked Desert Dumplings (the same food); Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts); Eat Dragonbreath Chili last, after your food. Not in Forever today: Elemental Sharpening Stone (-1.2% / -1.1%).

**Notes on the lists:**

- Spiritcaller Leggings: its stats changed in the simulator's data after this page's (no expertise now, 11 spell power and 11 healing instead; Strength 16 to 18, Agility 14 to 12, Intellect 15 to 14): re-chosen at the next update.

---
*Generated by `_reference/data/render_modes.py` on 2026-12-10 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

