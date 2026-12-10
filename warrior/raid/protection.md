# Protection Warrior — Raid (group)

[Warrior](../README.md) > [Raid (group)](README.md) > Protection

**[Protection — Raid tank](../research/raid/builds/protection-ml-tank.md)** (17/3/31) — [open the talent tree](https://talentsforever.com/warrior/60/35300103002-03-050530020330001351-12)

> 🔬 Derived build: found by this project's deep search over every legal build of the spec in the community's raid simulator, on tank value (threat and damage taken), then raced against the spec's builds. A model of the beta, to check at launch.

## How to play

**Setup, before the pull:** **Defensive Stance**: the simulator starts the fight in it, and the rotation below assumes it.

**Before the pull, then keep up all fight:** **Battle Shout**.

**Then press the first one that is ready**, top to bottom:

1. **Heroic Strike** when you have 40+ rage; no global cooldown, so press it alongside the others
2. **Shield Block**; no global cooldown, so press it alongside the others
3. **Revenge** after you block, dodge or parry
4. **Bloodrage** when you have less than 90 rage; no global cooldown, so press it alongside the others
5. **Shield Slam**
6. **Sunder Armor**: stack it to 5 on the target
7. **Heroic Strike** when you have 34+ rage; no global cooldown, so press it alongside the others
8. **Sunder Armor**

**Sunder Armor** is your filler: cast it whenever nothing above is ready.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Rend**: keep it on the target (about 10 times a fight; a line below the eight the short list has room for)
- **Shield Wall**: when a hit could kill you: much less damage taken for a few seconds, on a long cooldown
- Use your trinkets and a potion together with your big cooldowns.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

## Why this rotation

Protection tanks in **Defensive Stance** with a shield: **Shield Block** every time it is ready, **Revenge** right after it whenever it lights up, **Shield Slam** on cooldown, **Sunder Armor** in the gaps and **Heroic Strike** queued with the rage left over: at 40 rage, or at 34 when **Shield Block**, **Revenge** and **Shield Slam** are not ready. **Thunder Clap** and **Demoralizing Shout** are not on the list, and **Shield Wall** is yours to time.

**Why it works**

- **Shield Block** (10 rage, 5-second cooldown) comes first among your presses: 75% more block chance for 7 seconds or 2 blocks, and each block gives 5 rage with **Shield Specialization** and opens **Revenge**. The simulator presses it about 35 times a fight; adding it measured 8.4% more tank value, and pressing it without waiting for 40 rage 2.2% more.
- **Revenge** is your first attack: 5 rage (2 with **Focused Rage**) for high threat, usable only for 5 seconds after you block, dodge or parry, so a missed window is lost. It is over a third of your threat in the simulator, which measured it better right after **Shield Block** and above **Shield Slam**.
- **Shield Slam** (20 rage, 17 with **Focused Rage**, 6-second cooldown) is your hardest hit, made stronger by your block value, and causes very high threat; the simulator casts it about 26 times a fight, almost every time it is ready.
- **Heroic Strike** is about a fifth of your threat in the simulator. It goes on your next swing, off the global cooldown, so you can queue it on top of everything else; queueing it at 40 rage, or at 34 only while **Shield Block**, **Revenge** and **Shield Slam** are not ready, keeps enough rage for them. The re-tune of 2026-11-21 added the 40-rage rule above the others, and the re-tune on trainer ranks of 2026-11-22 kept it (no change measured ahead of it); once the boss is below 20% of its health, only the 34-rage one is left.
- **Sunder Armor** (stacked to 5, then as the filler) takes the remaining global cooldowns for 7% of your threat, and **Rend** (kept on the boss) adds a little, worth 0.5% of tank value in the simulator. Use **Bloodrage** whenever you are under 90 rage, about 3 times a fight.
- **Shield Wall** (60% less damage for 12 seconds, 15-minute cooldown) is near the top of the simulator's full list only because its boss hits the same all fight, so any use saves the same damage there (3.2% of tank value). In a real fight, save it for the dangerous moment.

**Caveats**

- The list has no **Thunder Clap** or **Demoralizing Shout** because the simulator's raid already has those debuffs on the boss (a druid's Demoralizing Roar stands in for the shout), so casting them only cost rage there; dropping **Thunder Clap** measured 0.8% better. In a real raid they are usually yours.
- **Shield Bash** is your interrupt (12-second cooldown). Dropping it as a filler measured 0.4% better, so the list leaves it out: keep it ready for a spell the boss must not finish.
- The simulator's boss only melees you: it does not model adds, tank swaps or damage spikes, so it never needs a **Taunt**.
- Build **Sunder Armor** to five stacks unless a rogue keeps Expose Armor up: in Forever, Expose Armor removes **Sunder Armor** and stops it stacking (combat logs on client 71139).

**When to change it**

- The simulator's raid already keeps 5 **Sunder Armor** stacks on the boss, so its list casts it for threat. When the stacks are yours, build them to 5 on the pull and refresh them before their 30 seconds run out.
- Keep **Thunder Clap** (bosses attack 20% slower in Forever, 30 seconds) and **Demoralizing Shout** (210 less attack power, 45 seconds) up unless another warrior or a druid's Demoralizing Roar covers them.
- Press **Shield Wall** for the worst moments: an enrage, a healer down, your health low.
- Adds: **Thunder Clap** hits up to 4 targets, **Challenging Shout** (10-minute cooldown) turns everything within 10 yards onto you for 6 seconds, and **Taunt** (8-second cooldown in Forever) takes back a single target.

## Talents

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arms | 17 | Improved Heroic Strike 3, Deflection 5, Improved Rend 3, Improved Overpower 1, Deep Wounds 3, Impale 2 |
| Fury | 3 | Cruelty 3 |
| Protection | 31 | Shield Specialization 5, Anticipation 5, Improved Revenge 3, Master of Defense 2, Defiance 3, Improved Sunder Armor 3, Concussion Blow 1, Focused Rage 3, Bastion 5, Shield Slam 1 |

## The numbers

Tank value 1.02: this build's threat and damage taken against the hand-written Protection build (12/5/34) (= 1.00) in the same True Pre-BiS gear; this build: threat 1790 a second, damage taken 245 a second. A class's tank value compares builds of that class only.

**How this pick was checked:** a short check on 2026-11-22 (every one-move and chain-move neighbour raced in a full raid, two rounds; nothing better) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

**This build in each list's set** (tank value against the page's reference build, the page setting, 10,000 fights on two seeds; True Pre-BiS is the page's tank value): Easy Pre-BiS 0.94; True Pre-BiS 1.02 (+9.3% over Easy Pre-BiS); True BiS 1.04 (+10.8% over Easy Pre-BiS).

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.1.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Helm of Awareness](https://www.wowhead.com/forever/item=18313) | Zevrim Thornhoof, Dire Maul, about 20% a run | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | - |
| Shoulders | [Stoneform Shoulders](https://www.wowhead.com/forever/item=13955) | Kirtonos the Herald, Scholomance, about 22% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Warrior's Embrace](https://www.wowhead.com/forever/item=10845) | Shade of Hakkar, The Temple of Atal'Hakkar, about 29% a run | [Enchant Chest - Absorption](https://www.wowhead.com/forever/spell=1249072) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Boneclenched Gauntlets](https://www.wowhead.com/forever/item=14525) | Ras Frostwhisper, Scholomance, about 14% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) (needs Thick Leather x5, Silken Thread) |
| Waist | [Handcrafted Mastersmith Girdle](https://www.wowhead.com/forever/item=13502) | Goraluk Anvilcrack, Blackrock Spire, about 21% a run | - |
| Legs | [Warmaster Legguards](https://www.wowhead.com/forever/item=12935) | Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Grimy Metal Boots](https://www.wowhead.com/forever/item=18521) | King Gordok, Dire Maul, about 24% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Honored), sold by Kelm Hargunth | - |
| Trinket | [Arena Grand Master](https://www.wowhead.com/forever/item=19024) | quest: Arena Grandmaster | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18466) | quest: Codex of Defense | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) (needs Essence of Air x2; Timbermaw Hold, Honored) |
| Off hand | [Intricately Runed Shield](https://www.wowhead.com/forever/item=18696) | Ras Frostwhisper, Scholomance, about 16% a run | [Enchant Shield - Greater Stamina](https://www.wowhead.com/forever/item=16217) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or quest: The Legend of Korrak (Horde) | - |


#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.4.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057) **PvP** | battleground (The League of Arathor (Alliance) or The Defilers (Horde), Exalted), The League of Arathor reputation | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511) | crafted, Leatherworking | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Breastplate of the Chromatic Flight](https://www.wowhead.com/forever/item=12895) | quest (its turn-in comes from the auction house), quest: Breastplate of the Chromatic Flight | [Enchant Chest - Absorption](https://www.wowhead.com/forever/spell=1249072) |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or sold by Kelm Hargunth (Horde) | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Kelm Hargunth | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(no raced alternative in the records)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18466) | quest: Codex of Defense | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [The Immovable Object](https://www.wowhead.com/forever/item=19321) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Shield - Lesser Protection](https://www.wowhead.com/forever/spell=13464) |
| Ranged/relic | [Ancient Bone Bow](https://www.wowhead.com/forever/item=18680) | Lord Alexei Barov, Scholomance, about 2.4% a run; Doctor Theolen Krastinov (2.1%) drops it too | - |

*Currency: 300 Tarnished Undermine Reals.*

#### True BiS

*everything obtainable: True Pre-BiS plus raid content open when these lists were made (only the summoned Abyssal lords of Silithus; the raids, The Barrow Deeps, Hyjal Summit and Onyxia's Lair, opened on 2026-12-09, after the lists); the set differs from True Pre-BiS only where a raid-class item wins.* Average item level 61.5. Here it also differs from True Pre-BiS outside the raid slots, in Trinket (Arena Grand Master), Ranged/relic (Blackcrow): the True BiS make chose them with its raid items in the set.

| Slot | Item | From | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) (needs Sulfuric Acid x4, Magenta Dye x4) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09; otherwise [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057), not raced)* | a raid of 2026-12-09, Blacksmithing | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511) | crafted, Leatherworking | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) (needs Essence of Fire) |
| Chest | [Breastplate of the Chromatic Flight](https://www.wowhead.com/forever/item=12895) | quest (its turn-in comes from the auction house), quest: Breastplate of the Chromatic Flight | [Enchant Chest - Absorption](https://www.wowhead.com/forever/spell=1249072) |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or sold by Kelm Hargunth (Horde) | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Heavy Thorium Gauntlets](https://www.wowhead.com/forever/item=279264) *(a raid reward, from 2026-12-09; otherwise [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940), not raced)* | a raid of 2026-12-09, Blacksmithing | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Kelm Hargunth | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) *(no raced alternative in the records)* | world drop: the auction house, about 150 gold | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Arena Grand Master](https://www.wowhead.com/forever/item=19024) | quest: Arena Grandmaster | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) (needs Righteous Orb x2) |
| Off hand | [The Immovable Object](https://www.wowhead.com/forever/item=19321) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or sold by Grunnda Wolfheart (Horde) | [Enchant Shield - Lesser Protection](https://www.wowhead.com/forever/spell=13464) |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

*Currency: 300 Tarnished Undermine Reals.*

*Tank sets are chosen on tank value (threat and damage taken) in the community simulator, with the lists' pools and rules, the set bonuses and each list taking the list below's set when that is better; not yet for tanks: no-PvP and faction sets, a check against published lists, the hit line and the effect race (the next pass).*

**Consumables:** Flask: Flask of the Titans (made by alchemists (recipe from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix); about 20 gold); Food: Flank au Poivre (crafted; about 17 silver); Potion: Mighty Rage Potion (made by alchemists; about 84 silver); Elixirs: Elixir of the Mongoose (made by alchemists; about 90 silver), Elixir of Lesser Fortitude (made by alchemists (trainer recipe); about 10 silver), Gift of Arthas (made by alchemists; about 40 silver), Elixir of Greater Defense (made by alchemists; about 11 silver); Also: Juju Power (turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko)), Juju Might (turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko)), Ground Scorpok Assay (a Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok)), Rumsey Rum Black Label (fished; the auction house; about 3 silver). (Prices: on one realm's Alliance auction house, November 2026.) Elixir of the Mongoose, or the Owl, Sages, Whale or Grizzly (the same 2% crit; one counts).

**Notes on the lists:**

- The Immovable Object: its block value changed in the simulator's data after this page's (79 to 66): re-chosen at the next update.

## Other builds of this spec

- [Protection (optimized)](../research/raid/builds/opt-prot-tank-raid-tank.md) (8/5/38) — [open the talent tree](https://talentsforever.com/warrior/60/35-05-250530022331201351-12)
- [Protection — Raid Tank](../research/raid/builds/prot-raid-tank.md) (12/5/34) — [open the talent tree](https://talentsforever.com/warrior/60/3500301-05-150533020311001351-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-10 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

