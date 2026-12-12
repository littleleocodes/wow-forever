# Protection Warrior — Raid (group)

[Warrior](../README.md) > [Raid (group)](README.md) > Protection

**[Protection — Raid tank](../research/raid/builds/protection-ml-tank.md)** (17/3/31) — [open the talent tree](https://talentsforever.com/warrior/60/35300103002-03-050530020330001351-12)

> 🔬 Derived build: found by this project's deep search over every legal build of the spec in the community's raid simulator, on tank value (threat and damage taken), then raced against the spec's builds. A model of the beta, to check at launch.

## How to play

<details open>
<summary>The rotation, step by step</summary>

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

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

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

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Arms | 17 | Improved Heroic Strike 3, Deflection 5, Improved Rend 3, Improved Overpower 1, Deep Wounds 3, Impale 2 |
| Fury | 3 | Cruelty 3 |
| Protection | 31 | Shield Specialization 5, Anticipation 5, Improved Revenge 3, Master of Defense 2, Defiance 3, Improved Sunder Armor 3, Concussion Blow 1, Focused Rage 3, Bastion 5, Shield Slam 1 |

</details>

## The numbers

<details>
<summary>Tank value, how the build was checked, and the three gear lists</summary>

Tank value 1.02: this build's threat and damage taken against the hand-written Protection build (12/5/34) (= 1.00) in the same True Pre-BiS gear; this build: threat 1790 a second, damage taken 245 a second. A class's tank value compares builds of that class only.

**How this pick was checked:** a short check on 2026-11-22 (every one-move and chain-move neighbour raced in a full raid, two rounds; nothing better) (under that date's simulator and rotation); no talent search or short check yet in the current setup (since 2026-12-10): one follows in the optimality pass.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

**This build in each list's set** (tank value against the page's reference build, the page setting, 10,000 fights on two seeds; True Pre-BiS is the page's tank value):

| List | Tank value | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 0.94 | - |
| True Pre-BiS | 1.02 | +9.3% over Easy Pre-BiS |
| True BiS | 1.04 | +10.8% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 61.1.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Helm of Awareness](https://www.wowhead.com/forever/item=18313) | Zevrim Thornhoof, Dire Maul, about 20% a run | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | - |
| Shoulders | [Stoneform Shoulders](https://www.wowhead.com/forever/item=13955) | Kirtonos the Herald, Scholomance, about 22% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Warrior's Embrace](https://www.wowhead.com/forever/item=10845) | Shade of Hakkar, The Temple of Atal'Hakkar, about 29% a run | [Enchant Chest - Absorption](https://www.wowhead.com/forever/spell=1249072) |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936) | Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Boneclenched Gauntlets](https://www.wowhead.com/forever/item=14525) | Ras Frostwhisper, Scholomance, about 14% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) |
| Waist | [Handcrafted Mastersmith Girdle](https://www.wowhead.com/forever/item=13502) | Goraluk Anvilcrack, Blackrock Spire, about 21% a run | - |
| Legs | [Warmaster Legguards](https://www.wowhead.com/forever/item=12935) | Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Grimy Metal Boots](https://www.wowhead.com/forever/item=18521) | King Gordok, Dire Maul, about 24% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP** *(Horde only)* | battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | - |
| Trinket | [Arena Grand Master](https://www.wowhead.com/forever/item=19024) | quest: Arena Grandmaster | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18466) | quest: Codex of Defense | - |
| Main hand | [Dal'Rend's Sacred Charge](https://www.wowhead.com/forever/item=12940) | Warchief Rend Blackhand, Blackrock Spire, about 15% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Intricately Runed Shield](https://www.wowhead.com/forever/item=18696) | Ras Frostwhisper, Scholomance, about 16% a run | [Enchant Shield - Greater Stamina](https://www.wowhead.com/forever/item=16217) |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107) | quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Helm of the Mountain](https://www.wowhead.com/forever/item=17734), about 0.4% less tank value<br>dungeon, Landslide, Maraudon | [Golem Skull Helm](https://www.wowhead.com/forever/item=11746), about the same as the 2nd<br>dungeon, Magmus, Blackrock Depths | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.3% less tank value<br>dungeon, Immol'thar, Dire Maul | [Horn of Ve'han](https://www.wowhead.com/forever/item=275736), about 1.1% less tank value<br>quest: Work Well Done | - |
| Shoulders | [Spaulders of Valor](https://www.wowhead.com/forever/item=16733), about 0.1% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Bile-etched Spaulders](https://www.wowhead.com/forever/item=18384), about the same as the 2nd<br>dungeon, Immol'thar, Dire Maul | - |
| Back | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about 0.2% less tank value<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Ursa's Embrace](https://www.wowhead.com/forever/item=21322), about 0.3% less tank value<br>quest: Winterfall Activity | [Kromcrush's Chestplate](https://www.wowhead.com/forever/item=18503), about the same as the 2nd<br>dungeon, Captain Kromcrush, Dire Maul | - |
| Wrist | [Magically Sealed Bracers](https://www.wowhead.com/forever/item=18351), about the same<br>Magister Kalendris, Dire Maul, about 20% a run | [Black Steel Bindings](https://www.wowhead.com/forever/item=22205), about the same as the 2nd<br>dungeon, Dark Coffer, Blackrock Depths | - |
| Hands | [Gauntlets of Valor](https://www.wowhead.com/forever/item=16737), about 0.2% less tank value<br>Ramstein the Gorger, Stratholme, about 16% a run | [Gauntlets of Deftness](https://www.wowhead.com/forever/item=22410), about the same as the 2nd<br>dungeon, Baron Rivendare, Stratholme | Thick Leather x5, Silken Thread |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232), about 0.4% less tank value<br>Urok Doomhowl, Blackrock Spire, about 24% a run | **Alliance:** [Stormpike Plate Girdle](https://www.wowhead.com/forever/item=19091) **PvP**, about 0.7% less tank value<br>battleground (Stormpike Guard, Honored), sold by Gaelden Hammersmith<br>**Horde:** [Frostwolf Plate Belt](https://www.wowhead.com/forever/item=19087) **PvP**, about 0.7% less tank value<br>battleground (Frostwolf Clan, Honored), sold by Grunnda Wolfheart | - |
| Legs | [Legplates of Valor](https://www.wowhead.com/forever/item=16732), about 0.3% less tank value<br>Baron Rivendare, Stratholme, about 9.3% a run | [Legplates of the Eternal Guardian](https://www.wowhead.com/forever/item=11927), about the same as the 2nd<br>the Chest of the Seven, Blackrock Depths, about 25% | - |
| Feet | [Ribsteel Footguards](https://www.wowhead.com/forever/item=13259), about 0.9% less tank value<br>dungeon, Urok Doomhowl, Blackrock Spire | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 18% a run | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.2% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Ezra's Seal of Authenticity](https://www.wowhead.com/forever/item=276396), about 0.4% less tank value<br>Ezra Grimm, Stratholme, about 29% a run | **Alliance:** [Ezra's Seal of Authenticity](https://www.wowhead.com/forever/item=276396), about the same as the 2nd<br>Ezra Grimm, Stratholme, about 29% a run<br>**Horde:** [Masons Fraternity Ring](https://www.wowhead.com/forever/item=9533), about the same as the 2nd<br>quest: Divino-matic Rod | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about the same<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Ezra's Seal of Authenticity](https://www.wowhead.com/forever/item=276396), about 0.1% less tank value<br>Ezra Grimm, Stratholme, about 29% a run | **Alliance:** [Ezra's Seal of Authenticity](https://www.wowhead.com/forever/item=276396), about the same as the 2nd<br>Ezra Grimm, Stratholme, about 29% a run<br>**Horde:** [Masons Fraternity Ring](https://www.wowhead.com/forever/item=9533), about the same as the 2nd<br>quest: Divino-matic Rod | - |
| Trinket | [Vigilance Charm](https://www.wowhead.com/forever/item=18370), about 1.6% less tank value<br>Immol'thar, Dire Maul, about 19% a run | [Smotts' Compass](https://www.wowhead.com/forever/item=4130), about the same as the 2nd<br>quest: Facing Negolash | - |
| Trinket | [Vigilance Charm](https://www.wowhead.com/forever/item=18370), about the same<br>Immol'thar, Dire Maul, about 19% a run | [Smotts' Compass](https://www.wowhead.com/forever/item=4130), about 0.8% less tank value<br>quest: Facing Negolash | - |
| Main hand | [Fiendish Machete](https://www.wowhead.com/forever/item=18310), about the same<br>Alzzin the Wildshaper, Dire Maul, about 17% a run | [Bonechill Hammer](https://www.wowhead.com/forever/item=14487), about 0.4% less tank value<br>dungeon, Ras Frostwhisper, Scholomance | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Draconian Deflector](https://www.wowhead.com/forever/item=12602), about the same<br>General Drakkisath, Blackrock Spire, about 23% a run | [Barrier Shield](https://www.wowhead.com/forever/item=18499), about the same as the 2nd<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | - |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651), about the same<br>Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | **Alliance:** [Thornflinger](https://www.wowhead.com/forever/item=16622), about the same as the 2nd<br>quest: Wildkin of Elune<br>**Horde:** [Satyr's Bow](https://www.wowhead.com/forever/item=18323), about the same as the 2nd<br>Zevrim Thornhoof, Dire Maul, about 18% a run | - |

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 62.4.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057) **PvP** *(Alliance only)* | battleground (The League of Arathor, Exalted), The League of Arathor reputation | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511) | crafted, Leatherworking | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Breastplate of the Chromatic Flight](https://www.wowhead.com/forever/item=12895) | quest (its turn-in comes from the auction house), quest: Breastplate of the Chromatic Flight | [Enchant Chest - Absorption](https://www.wowhead.com/forever/spell=1249072) |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP** *(Alliance only)* | battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** *(Horde only)* | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18466) | quest: Codex of Defense | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [The Immovable Object](https://www.wowhead.com/forever/item=19321) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Shield - Lesser Protection](https://www.wowhead.com/forever/spell=13464) |
| Ranged/relic | [Ancient Bone Bow](https://www.wowhead.com/forever/item=18680) | Lord Alexei Barov, Scholomance, about 2.4% a run; Doctor Theolen Krastinov (2.1%) drops it too | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Stalwart Helm](https://www.wowhead.com/forever/item=250599), about 0.8% less tank value<br>crafted, Blacksmithing | [Helm of Awareness](https://www.wowhead.com/forever/item=18313), about the same as the 2nd<br>Zevrim Thornhoof, Dire Maul, about 20% a run | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.3% less tank value<br>dungeon, Immol'thar, Dire Maul | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | **Alliance:** [Highlander's Lamellar Spaulders](https://www.wowhead.com/forever/item=20058) **PvP**, about the same<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about the same<br>battleground (The Defilers, Exalted), The Defilers reputation | **Alliance:** [Pauldrons of Heroism](https://www.wowhead.com/forever/item=226867), about 0.4% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde)<br>**Horde:** [Defiler's Plate Spaulders](https://www.wowhead.com/forever/item=20212) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 0.6% less tank value<br>Baron Rivendare, Stratholme, about 14% a run | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Chestguard of Heroism](https://www.wowhead.com/forever/item=226872), about 0.1% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Breastplate of Heroism](https://www.wowhead.com/forever/item=226862), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.4% less tank value<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Runed Golem Shackles](https://www.wowhead.com/forever/item=12550), about the same as the 2nd<br>dungeon, Blackrock Depths | - |
| Hands | **Alliance:** [Handguards of Heroism](https://www.wowhead.com/forever/item=226870), about 0.2% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde)<br>**Horde:** [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP**, about the same<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | **Alliance:** [Boneclenched Gauntlets](https://www.wowhead.com/forever/item=14525), about 0.5% less tank value<br>Ras Frostwhisper, Scholomance, about 14% a run<br>**Horde:** [Handguards of Heroism](https://www.wowhead.com/forever/item=226870), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Waist | [Handcrafted Mastersmith Girdle](https://www.wowhead.com/forever/item=13502), about 0.6% less tank value<br>Goraluk Anvilcrack, Blackrock Spire, about 21% a run | [Waistguard of Heroism](https://www.wowhead.com/forever/item=226866), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Legs | **Alliance:** [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP**, about the same<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Legguards of Heroism](https://www.wowhead.com/forever/item=226868), about 0.2% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | **Alliance:** [Legguards of Heroism](https://www.wowhead.com/forever/item=226868), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde)<br>**Horde:** [Legplates of Valor](https://www.wowhead.com/forever/item=16732), about the same as the 2nd<br>Baron Rivendare, Stratholme, about 9.3% a run | - |
| Feet | *without the auction house:* [Grimy Metal Boots](https://www.wowhead.com/forever/item=18521), about 0.2% less tank value<br>King Gordok, Dire Maul, about 24% a run | [Shalehusk Boots](https://www.wowhead.com/forever/item=11787), about the same as the 2nd<br>Panzor the Invincible, Blackrock Depths, about 20% a run | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.3% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about 0.3% less tank value<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Innervating Band](https://www.wowhead.com/forever/item=18701), about the same as the 2nd<br>dungeon, Scholomance | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.1% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about 0.1% less tank value<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | **Alliance:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard, Exalted), sold by Gaelden Hammersmith<br>**Horde:** [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Frostwolf Clan, Exalted), sold by Grunnda Wolfheart | - |
| Trinket | [Arena Grand Master](https://www.wowhead.com/forever/item=19024), about 0.2% less tank value<br>quest: Arena Grandmaster | **Alliance:** [Stormpike Insignia Rank 6](https://www.wowhead.com/forever/item=17904), about 0.5% less tank value<br>reputation (Revered or Exalted), quest: The Eye of Command<br>**Horde:** [Frostwolf Insignia Rank 6](https://www.wowhead.com/forever/item=17909), about 0.5% less tank value<br>reputation (Revered or Exalted), quest: The Eye of Command | - |
| Trinket | [Arena Grand Master](https://www.wowhead.com/forever/item=19024), about the same<br>quest: Arena Grandmaster | **Alliance:** [Stormpike Insignia Rank 6](https://www.wowhead.com/forever/item=17904), about the same as the 2nd<br>reputation (Revered or Exalted), quest: The Eye of Command<br>**Horde:** [Frostwolf Insignia Rank 6](https://www.wowhead.com/forever/item=17909), about the same as the 2nd<br>reputation (Revered or Exalted), quest: The Eye of Command | - |
| Main hand | [Bagh Nakh](https://www.wowhead.com/forever/item=250618), about 0.5% less tank value<br>crafted, Blacksmithing | [Krol Blade](https://www.wowhead.com/forever/item=2244), about 0.7% less tank value<br>auction house | Righteous Orb x2 |
| Off hand | [Skullflame Shield](https://www.wowhead.com/forever/item=1168), about 1.3% less tank value<br>auction house | [Raptorscale Bulwark](https://www.wowhead.com/forever/item=280014), about 1.6% less tank value<br>Tor'Rel, The Shaper's Terrace, about 31% a run | - |
| Ranged/relic | [Eaglehorn Long Bow](https://www.wowhead.com/forever/item=13023), about 0.1% less tank value<br>The Razza, Feralas, about 3.3% a kill | [Bloodseeker](https://www.wowhead.com/forever/item=19107), about the same as the 2nd<br>quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | - |

*Currency: 300 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 61.5. Here it differs from True Pre-BiS outside the raid slots, in Trinket (Arena Grand Master), Ranged/relic (Blackcrow): the True BiS make chose them with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Lionheart Helm](https://www.wowhead.com/forever/item=12640) | crafted, Blacksmithing | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Shoulders of Glory](https://www.wowhead.com/forever/item=273946) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511) | crafted, Leatherworking | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Breastplate of the Chromatic Flight](https://www.wowhead.com/forever/item=12895) | quest (its turn-in comes from the auction house), quest: Breastplate of the Chromatic Flight | [Enchant Chest - Absorption](https://www.wowhead.com/forever/spell=1249072) |
| Wrist | [Berserker Bracers](https://www.wowhead.com/forever/item=19578) **PvP** | battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Heavy Thorium Gauntlets](https://www.wowhead.com/forever/item=279264) *(a raid reward, from 2026-12-09)* | crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Valiant's Waistguard](https://www.wowhead.com/forever/item=272403) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Legs | [Outrider's Chain Leggings](https://www.wowhead.com/forever/item=22673) **PvP** *(Horde only)* | battleground (Warsong Outriders, Exalted), sold by Kelm Hargunth | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Furbolg Berserker's Boots](https://www.wowhead.com/forever/item=287033) | world drop: the auction house | [Enchant Boots - Greater Agility](https://www.wowhead.com/forever/item=16245) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Trinket | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Arena Grand Master](https://www.wowhead.com/forever/item=19024) | quest: Arena Grandmaster | - |
| Main hand | [Persuader](https://www.wowhead.com/forever/item=22384) | crafted, Blacksmithing | [Enchant Weapon - Crusader](https://www.wowhead.com/forever/spell=20007) |
| Off hand | [The Immovable Object](https://www.wowhead.com/forever/item=19321) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Shield - Lesser Protection](https://www.wowhead.com/forever/spell=13464) |
| Ranged/relic | [Blackcrow](https://www.wowhead.com/forever/item=12651) | Shadow Hunter Vosh'gajin, Blackrock Spire, about 14% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Faceguard of Heroism](https://www.wowhead.com/forever/item=226869), about 0.8% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Helm of Awareness](https://www.wowhead.com/forever/item=18313), about the same as the 2nd<br>Zevrim Thornhoof, Dire Maul, about 20% a run | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.3% less tank value<br>dungeon, Immol'thar, Dire Maul | [Amulet of the Darkmoon](https://www.wowhead.com/forever/item=19491), about the same as the 2nd<br>quest: 1200 Tickets - Amulet of the Darkmoon | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | *without the raids:* [Pauldrons of Glory](https://www.wowhead.com/forever/item=273950), about 0.3% less tank value<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | **Alliance:** [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057) **PvP**, about 0.7% less tank value<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about 0.7% less tank value<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 0.8% less tank value<br>Baron Rivendare, Stratholme, about 14% a run | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same as the 2nd<br>dungeon, General Drakkisath, Blackrock Spire | Essence of Fire |
| Chest | [Chestguard of Heroism](https://www.wowhead.com/forever/item=226872), about 0.1% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Warrior's Embrace](https://www.wowhead.com/forever/item=10845), about the same as the 2nd<br>Shade of Hakkar, The Temple of Atal'Hakkar, about 29% a run | - |
| Wrist | [Forest Stalker's Bracers](https://www.wowhead.com/forever/item=19587) **PvP**, about 0.4% less tank value<br>battleground (Silverwing Sentinels (Alliance) or Warsong Outriders (Horde), Exalted), sold by Illiyana Moonblaze (Alliance) or Kelm Hargunth (Horde) | [Sentinel's Wristguards](https://www.wowhead.com/forever/item=250582) *(you need Blacksmithing)*, about the same as the 2nd<br>crafted, Blacksmithing | - |
| Hands | *without the raids:* **Alliance:** [Theramore Gauntlets](https://www.wowhead.com/forever/item=271940) **PvP**, about 0.3% less tank value<br>battleground (Theramore Expeditionary Force, Exalted), Theramore Expeditionary Force reputation<br>**Horde:** [Raider Gauntlets](https://www.wowhead.com/forever/item=272095) **PvP**, about 0.3% less tank value<br>battleground (Darkspear Raiders, Exalted), Darkspear Raiders reputation | [Handguards of Heroism](https://www.wowhead.com/forever/item=226870), about 0.6% less tank value<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Waist | [Handcrafted Mastersmith Girdle](https://www.wowhead.com/forever/item=13502), about 0.7% less tank value<br>Goraluk Anvilcrack, Blackrock Spire, about 21% a run | [Blackmaw Chain Belt](https://www.wowhead.com/forever/item=280067), about the same as the 2nd<br>Blackmaw Behemoth, Blackmaw Hold, about 29% a run | - |
| Legs | **Alliance:** [Sentinel's Chain Leggings](https://www.wowhead.com/forever/item=22748) **PvP**, about the same<br>battleground (Silverwing Sentinels, Exalted), sold by Illiyana Moonblaze<br>**Horde:** [Titanic Leggings](https://www.wowhead.com/forever/item=22385), about 0.2% less tank value<br>crafted, Blacksmithing | **Alliance:** [Titanic Leggings](https://www.wowhead.com/forever/item=22385), about the same as the 2nd<br>crafted, Blacksmithing<br>**Horde:** [Legguards of Heroism](https://www.wowhead.com/forever/item=226868), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Feet | *without the auction house:* [Grimy Metal Boots](https://www.wowhead.com/forever/item=18521), about 0.1% less tank value<br>King Gordok, Dire Maul, about 24% a run | [Shalehusk Boots](https://www.wowhead.com/forever/item=11787), about 0.4% less tank value<br>Panzor the Invincible, Blackrock Depths, about 20% a run | - |
| Finger | [Ring of Awareness](https://www.wowhead.com/forever/item=272409), about 0.5% less tank value<br>Pix Xizzix, for Tarnished Undermine Reals | [Don Julio's Band](https://www.wowhead.com/forever/item=19325) **PvP**, about the same as the 2nd<br>battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | - |
| Finger | **Alliance:** [Protector's Band](https://www.wowhead.com/forever/item=19514) **PvP**, about 0.1% less tank value<br>battleground (Silverwing Sentinels, Honored), sold by Illiyana Moonblaze<br>**Horde:** [Legionnaire's Band](https://www.wowhead.com/forever/item=19510) **PvP**, about 0.1% less tank value<br>battleground (Warsong Outriders, Honored), sold by Kelm Hargunth | [Ring of Awareness](https://www.wowhead.com/forever/item=272409), about the same as the 2nd<br>Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | **Alliance:** [Stormpike Insignia Rank 6](https://www.wowhead.com/forever/item=17904), about 0.4% less tank value<br>reputation (Revered or Exalted), quest: The Eye of Command<br>**Horde:** [Frostwolf Insignia Rank 6](https://www.wowhead.com/forever/item=17909), about 0.4% less tank value<br>reputation (Revered or Exalted), quest: The Eye of Command | [Onyxia Blood Talisman](https://www.wowhead.com/forever/item=18406), about the same as the 2nd<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | - |
| Trinket | [Onyxia Blood Talisman](https://www.wowhead.com/forever/item=18406), about 0.2% less tank value<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18466), about the same as the 2nd<br>quest: Codex of Defense | - |
| Main hand | [Greenhammer](https://www.wowhead.com/forever/item=279261), about 0.3% less tank value<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Ironwood Blade](https://www.wowhead.com/forever/item=279259), about the same as the 2nd<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | Righteous Orb x2 |
| Off hand | [Evergreen Shield](https://www.wowhead.com/forever/item=279262), about 0.2% less tank value<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Skullflame Shield](https://www.wowhead.com/forever/item=1168), about 1.6% less tank value<br>auction house | - |
| Ranged/relic | [Bloodseeker](https://www.wowhead.com/forever/item=19107), about the same<br>quest: Korrak the Bloodrager (Alliance) or The Legend of Korrak (Horde) | [Ancient Bone Bow](https://www.wowhead.com/forever/item=18680), about the same as the 2nd<br>Lord Alexei Barov, Scholomance, about 2.4% a run; Doctor Theolen Krastinov (2.1%) drops it too | - |

*Currency: 300 Tarnished Undermine Reals.*

</details>

</details>

> **Notes on the lists**
>
> - The Immovable Object: its block value changed in the simulator's data after this page's (79 to 66): re-chosen at the next update.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which. Tank sets are chosen on tank value (threat and damage taken) in the community simulator, with the lists' pools and rules, the set bonuses and each list taking the list below's set when that is better; not yet for tanks: no-PvP and faction sets, a check against published lists, the hit line and the effect race (the next pass).

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The six core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 40% of them.
> The gains are tank value (threat and damage taken, weighted evenly), measured on 2026-12-12 in this page's True Pre-BiS tank set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +2.8% | 14 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +2.0% | 14 |
| Elixir of Greater Defense | +450 armor, 1 hour | +1.8% | 14 |
| Flank au Poivre | +20 Agility (Well Fed), 15 min | +1.6% | 26 |
| Juju Power | +30 Strength, 30 min | +1.2% | 18 |
| Mighty Rage Potion | +60 Strength and rage, 20 sec, once a pull | +1.2% | 20 |

Each gain is the tank value you lose without the item, all the others on: threat and damage taken, weighted evenly. The gains do not add up.

Raced in the potion's place: Greater Stoneshield Potion, +6.8% tank value (much less damage taken, less threat). The page's set still drinks Mighty Rage Potion; bring Stoneshield for hard-hitting bosses. It takes the potion's place on those pulls, so the night's 20 potions can be any mix of the two.

<details>
<summary>Where they come from</summary>

- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Ground Scorpok Assay**: A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.
- **Elixir of Greater Defense**: Alchemy.
- **Flank au Poivre**: Cooking. The recipe drops in Mount Hyjal.
- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.
- **Mighty Rage Potion**: Alchemy.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +0.7% | 34 |
| Gift of Arthas | +10 Shadow resistance, and a chance to weaken attackers (a proc), 30 min | +0.4% | 18 |

<details>
<summary>Where they come from</summary>

- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Gift of Arthas**: Alchemy.

</details>

### Health

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of the Titans | +1,200 health, 2 hours | health (not in tank value) | 2 |
| Elixir of Lesser Fortitude | +120 health, 1 hour | health (not in tank value) | 14 |
| Rumsey Rum Black Label | +15 Stamina, 15 min | health (not in tank value) | 26 |

Tank value counts threat and damage taken, not health, so these read no gain in the model. Health is what carries you through a spike the healers have not caught up with: keep them for the hard pulls.

<details>
<summary>Where they come from</summary>

- **Flask of the Titans**: Alchemy. The recipe drops from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix sells it.
- **Elixir of Lesser Fortitude**: Alchemy (trainer recipe).
- **Rumsey Rum Black Label**: Fished; the auction house.

</details>

### Shopping list for one raid night

- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Ground Scorpok Assay (turn-in)
- [ ] 14 × Elixir of Greater Defense
- [ ] 26 × Flank au Poivre
- [ ] 18 × Juju Power (turn-in)
- [ ] 20 × Mighty Rage Potion
- [ ] 34 × Juju Might (turn-in)
- [ ] 18 × Gift of Arthas
- [ ] 2 × Flask of the Titans
- [ ] 14 × Elixir of Lesser Fortitude
- [ ] 26 × Rumsey Rum Black Label
- [ ] Greater Stoneshield Potion for hard-hitting bosses (shares the potion cooldown)

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced for its spot on tank value (threat and damage taken) in the consumable pass of 2026-11-29/30. A change that gives up a survival stat for threat is a pair, and the page keeps the survival item.
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS tank set, the page setting (full raid, 180 s fights, in front of the boss), 12,000 fights on seeds 1 and 2, each item taken away in turn. Tank value weighs threat per second and damage taken per second evenly (the raid-tank profile).
- **Raced against the set, not in it:**
  - Elixir of Greater Fortitude for Elixir of Lesser Fortitude: about 0 / about 0 (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Lesser Fortitude: +0.2% / +0.2% (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Greater Defense: -1.7% / -1.7% (seeds 1 / 2)
  - Greater Stoneshield Potion for Mighty Rage Potion: +6.8% / +6.7% (seeds 1 / 2)
  - Dense Weightstone added (main hand): +0.3% / +0.3% (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of the Titans, 1 Elixir of the Mongoose, 1 Elixir of Lesser Fortitude, 2 Gift of Arthas, 1 Elixir of Greater Defense, 4 Flank au Poivre, 2 Juju Power, 6 Juju Might, 1 Ground Scorpok Assay, 4 Rumsey Rum Black Label.
  - Per boss pull: 1 Mighty Rage Potion.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Elixir of Lesser Fortitude, Gift of Arthas, Elixir of Greater Defense, Flank au Poivre, Juju Power, Juju Might, Ground Scorpok Assay, Rumsey Rum Black Label.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Protection (optimized)](../research/raid/builds/opt-prot-tank-raid-tank.md) (8/5/38) — [open the talent tree](https://talentsforever.com/warrior/60/35-05-250530022331201351-12)
- [Protection — Raid Tank](../research/raid/builds/prot-raid-tank.md) (12/5/34) — [open the talent tree](https://talentsforever.com/warrior/60/3500301-05-150533020311001351-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

