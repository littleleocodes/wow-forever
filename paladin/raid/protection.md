# Protection Paladin — Raid (group)

[Paladin](../README.md) > [Raid (group)](README.md) > Protection

**[Protection — Tank](../research/raid/builds/prot-tank.md)** (0/33/18) — [open the talent tree](https://talentsforever.com/paladin/60/-15310112513501031-50233300011-12)

## How to play

<details open>
<summary>The rotation, step by step</summary>

**Before the pull:** **Righteous Fury**, **Retribution Aura**, **Seal of the Crusader**.

**Keep up all fight:** **Seal of Fury**, **Righteous Fury**, **Retribution Aura**.

**Then press the first one that is ready**, top to bottom:

1. **Holy Strike** when Judgement is on cooldown
2. **Judgement**; no global cooldown, so press it alongside the others
3. **Consecration** when you have at least 25% mana
4. **Holy Shield**
5. **Hammer of Wrath** when the target is below 20% health

Between these, your white swings do the rest.

**Advanced: your cooldowns and extras.** Once the list above feels easy, add these:

- **Templar's Bulwark**: a cooldown, use it at the start of the fight and again whenever it is ready (about 1 time a fight)
- **Lay on Hands**: when you are about to die: a full heal on a long cooldown that empties your mana
- Use your trinkets together with your big cooldowns; your potion is a mana potion: drink it for when your mana runs low.

*The simulator's full rotation for this build, with every condition: [research rotation page](../research/raid/rotation.md).*

</details>

## Why this rotation

<details>
<summary>Why it works, its caveats, and when to change it</summary>

Most of your threat is Holy damage: **Righteous Fury** adds 80% to all your threat and another 90% to your Holy threat. Keep **Seal of Fury** and **Holy Shield** up, judge on cooldown, and press **Holy Strike** and **Consecration** (while you have a quarter of your mana or more) whenever they are ready; **Templar's Bulwark** and **Lay on Hands** are your big defensive buttons.

**Why it works**

- Before the pull: **Righteous Fury** (30 minutes; **Improved Righteous Fury** and **Iron Creed** only work while it is up), **Retribution Aura** and **Seal of the Crusader**. Your first **Judgement** judges the Crusader seal: the boss takes up to 161 more Holy damage, and your melee hits keep that judgement up all fight. Then **Seal of Fury** goes up and stays.
- **Seal of Fury** (30 seconds) adds 29 Holy damage plus 8% of your spell damage to every swing (rank 7; combat logs on client 71309, the official simulator's evidence EV-0262), and while you hold a shield each swing also gives you an absorb equal to that damage. Renew it just before it runs out (about 6 times a fight). The list starts from the official simulator's own Protection rotation (since 2026-10-31), which tanks with this seal.
- Press **Judgement** (8-second cooldown with **Improved Judgement**) whenever it is ready, and **Swift Judgement**, a second **Judgement** on its own 1-minute cooldown, whenever that is: both are off the global cooldown and do not use up the seal in Forever. Each judges **Seal of Fury** for about 131 Holy damage plus 35% of your spell damage (EV-0262) and a 3-second taunt: about 25 judgements a fight in the simulator, the two together.
- **Holy Shield** (10-second cooldown, 4 charges): 30% more block for 10 seconds, and every block deals 181 Holy damage plus 6.5% of your spell damage (EV-0262) with 20% extra threat and can trigger **Redoubt** and **Shield Specialization**'s mana. Forever's rank 4 is not in the official rotation; adding it measured 2.3-2.4% more tank value.
- **Holy Strike** and **Consecration** fill the rest. **Shieldsworn** takes 4 seconds off **Holy Strike**'s cooldown, so it comes back every 6 seconds (29 times a fight in the simulator). It also strikes with your shield: while **Holy Shield** is up, each one that lands deals its damage without spending a charge, it can return **Shield Specialization**'s mana, and for 6 seconds after it you can block spells. It goes right after **Judgement** when both are ready (0.4-0.6% more tank value with it at the top of the list), and with **Iron Creed** it makes up to 30% more threat and cuts your damage taken by up to 6% for 6 seconds (rank 3). **Consecration** threatens everything standing in it; the list keeps it for when you have a quarter of your mana or more (the re-tune of 2026-11-22: 0.3-0.5% more tank value).
- **Hammer of Wrath** (474 to 522 Holy damage, only below 20% of the boss's health) goes right after a white swing: 0.8% more tank value.
- **Templar's Bulwark** absorbs damage equal to your maximum health for 8 seconds, off the global cooldown; the simulator uses it as soon as it is ready, which its 3-minute fight allows once, at the pull (5-minute cooldown). It applies Forbearance for a minute, which locks you out of **Divine Protection**, **Divine Shield** and **Blessing of Protection**.
- **Lay on Hands** is near the end of the list with no health condition: in the simulator's fights nobody heals you, and using it whenever nothing above is ready measured 1.9-2.0% more tank value. It heals you for your maximum health but drains all your mana, and its cooldown is 20 minutes: in a raid with healers, keep it for when you are about to die.

**Caveats**

- Every **Judgement** of **Seal of Fury** taunts for 3 seconds. As the boss's main tank that costs nothing; as the second tank, it pulls the boss off the main tank. While another tank holds the boss, switch to **Seal of Righteousness** (its **Judgement** deals 170 to 186 Holy damage and does not taunt) or do not judge.
- **Seal of Righteousness** is in the simulator's list but switched off: the official rotation tanks with **Seal of Fury**, and turning the other seal on was among the rotation searches' tries and was never kept.
- Mana: you run dry for about a second of each 3-minute fight in the simulator. **Consecration** is the expensive button (565 mana); blocks give mana back through **Shield Specialization** and judgements through **Sanctified Judgement**.
- The simulator measures one boss. **Consecration** and **Holy Shield** work on everything that hits you; **Holy Strike** and **Judgement** only on your target.

**When to change it**

- To taunt (a tank swap, a loose add), judge it: with **Seal of Fury** up every **Judgement** taunts for 3 seconds, and **Swift Judgement** is a second one when **Judgement** is on cooldown.
- Hold **Templar's Bulwark** for a known damage spike or a healer death when the fight has one: the simulator spends it at the pull only because its fight fits a single use.
- Undead or Demons: **Exorcism** is in the list for them (the simulated boss is a Beast, so it never casts it), and **Holy Wrath** (a 2-second cast) hits and stuns every Undead and Demon within 20 yards. Neither was measured.

</details>

## Talents

<details>
<summary>Each tree's talents and ranks</summary>

| Tree | Points | Talents (ranks) |
|---|---|---|
| Protection | 33 | Divine Intellect 1, Redoubt 5, Guardian's Favor 1, Precision 3, Improved Hammer of Justice 1, Shield Specialization 2, Templar's Bulwark 1, Toughness 5, Anticipation 5, Improved Righteous Fury 3, Swift Judgement 1, Holy Shield 1, Iron Creed 3, Shieldsworn 1 |
| Retribution | 18 | Deflection 5, Conviction 3, Improved Judgement 2, Sanctified Judgement 3, Vindication 3, Eye for an Eye 1, Sacred Arbiter 1 |

</details>

## The numbers

<details>
<summary>Tank value, how the build was checked, and the three gear lists</summary>

Tank value 1.00: this build is the class's reference, in its True Pre-BiS gear (threat 1461 a second, damage taken 184 a second). A class's tank value compares builds of that class only.

**How this pick was checked:** no talent search or short check of its own in this entry's current setup; one follows in the optimality pass.

**Gear: the three lists** (each list's own set for this build; each item opens its Wowhead page):

**This build in each list's set** (tank value against the page's reference build, the page setting, 10,000 fights on two seeds; True Pre-BiS is the page's tank value):

| List | Tank value | Against Easy Pre-BiS |
|---|---|---|
| Easy Pre-BiS | 0.89 | - |
| True Pre-BiS | 1.00 | +12.8% over Easy Pre-BiS |
| True BiS | 1.00 | +13.3% over Easy Pre-BiS |

#### Easy Pre-BiS

*dungeons and quests: no crafted gear, no auction house, reputation up to Honored, a boss's drop at about one run in twelve or better, by live drop counts where there are enough, otherwise Classic's table at one in ten; enchants by the same idea: a common recipe (a trainer, a vendor, a reputation up to Honored) and ordinary materials.* Average item level 59.8.

<details>
<summary>The Easy Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Helm of Awareness](https://www.wowhead.com/forever/item=18313) | Zevrim Thornhoof, Dire Maul, about 20% a run | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | [Enchant Necklace - Healing Power](https://www.wowhead.com/forever/spell=1249058) |
| Shoulders | [Stoneform Shoulders](https://www.wowhead.com/forever/item=13955) | Kirtonos the Herald, Scholomance, about 22% a run | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340) | Baron Rivendare, Stratholme, about 14% a run | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Warrior's Embrace](https://www.wowhead.com/forever/item=10845) | Shade of Hakkar, The Temple of Atal'Hakkar, about 29% a run | [Enchant Chest - Absorption](https://www.wowhead.com/forever/spell=1249072) |
| Wrist | [Magically Sealed Bracers](https://www.wowhead.com/forever/item=18351) | Magister Kalendris, Dire Maul, about 20% a run | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Force Imbued Gauntlets](https://www.wowhead.com/forever/item=18383) | Illyanna Ravenoak, Dire Maul, about 23% a run | [Thick Armor Kit](https://www.wowhead.com/forever/item=8173) |
| Waist | [Blackmaw Chain Belt](https://www.wowhead.com/forever/item=280067) | Blackmaw Behemoth, Blackmaw Hold, about 29% a run | - |
| Legs | [Legplates of the Eternal Guardian](https://www.wowhead.com/forever/item=11927) | the Chest of the Seven, Blackrock Depths, about 25% | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Grimy Metal Boots](https://www.wowhead.com/forever/item=18521) | King Gordok, Dire Maul, about 24% a run | [Enchant Boots - Lesser Agility](https://www.wowhead.com/forever/spell=13637) |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | - |
| Finger | [Ezra's Seal of Authenticity](https://www.wowhead.com/forever/item=276396) | Ezra Grimm, Stratholme, about 29% a run | - |
| Trinket | [Mark of Tyranny](https://www.wowhead.com/forever/item=13966) | quest: General Drakkisath's Demise (Alliance) or For The Horde! (Horde) | - |
| Trinket | [Arena Grand Master](https://www.wowhead.com/forever/item=19024) | quest: Arena Grandmaster | - |
| Main hand | [Mastersmith's Hammer](https://www.wowhead.com/forever/item=18048) | Goraluk Anvilcrack, Blackrock Spire, about 22% a run | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [Barrier Shield](https://www.wowhead.com/forever/item=18499) | the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Enchant Shield - Greater Stamina](https://www.wowhead.com/forever/item=16217) |
| Ranged/relic | [Libram of Truth](https://www.wowhead.com/forever/item=22400) | Magmus, Blackrock Depths, about 16% a run | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Helm of the Mountain](https://www.wowhead.com/forever/item=17734), about 0.5% less tank value<br>dungeon, Landslide, Maraudon | [Lightforge Helm](https://www.wowhead.com/forever/item=16727), about 1.3% less tank value<br>Darkmaster Gandling, Scholomance, about 8.9% a run | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.6% less tank value<br>dungeon, Immol'thar, Dire Maul | [Verek's Collar](https://www.wowhead.com/forever/item=11755), about 1.4% less tank value<br>dungeon, Verek, Blackrock Depths | Pyrite x4, Rosecap x4 |
| Shoulders | [Spaulders of Valor](https://www.wowhead.com/forever/item=16733), about 0.4% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Bile-etched Spaulders](https://www.wowhead.com/forever/item=18384), about the same as the 2nd<br>dungeon, Immol'thar, Dire Maul | - |
| Back | [Shadow Prowler's Cloak](https://www.wowhead.com/forever/item=22269), about the same<br>dungeon, General Drakkisath, Blackrock Spire | [Blackveil Cape](https://www.wowhead.com/forever/item=11626), about the same as the 2nd<br>dungeon, High Interrogator Gerstahn, Blackrock Depths | Essence of Fire |
| Chest | [Ursa's Embrace](https://www.wowhead.com/forever/item=21322), about 0.8% less tank value<br>quest: Winterfall Activity | [Ornate Adamantium Breastplate](https://www.wowhead.com/forever/item=15413), about 1.2% less tank value<br>quest: In Dreams | - |
| Wrist | [Battleborn Armbraces](https://www.wowhead.com/forever/item=12936), about 0.3% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 18% a run | [Vigorsteel Vambraces](https://www.wowhead.com/forever/item=13951), about the same as the 2nd<br>Darkmaster Gandling, Scholomance, about 12% a run | - |
| Hands | [Quickdraw Gloves](https://www.wowhead.com/forever/item=18377), about 0.1% less tank value<br>dungeon, Immol'thar, Dire Maul | [Boneclenched Gauntlets](https://www.wowhead.com/forever/item=14525), about the same as the 2nd<br>Ras Frostwhisper, Scholomance, about 14% a run | Thick Leather x5, Silken Thread |
| Waist | [Marksman's Girdle](https://www.wowhead.com/forever/item=22232), about 0.3% less tank value<br>Urok Doomhowl, Blackrock Spire, about 24% a run | [Handcrafted Mastersmith Girdle](https://www.wowhead.com/forever/item=13502), about the same as the 2nd<br>Goraluk Anvilcrack, Blackrock Spire, about 21% a run | - |
| Legs | [Warmaster Legguards](https://www.wowhead.com/forever/item=12935), about 1.0% less tank value<br>Warchief Rend Blackhand, Blackrock Spire, about 19% a run | [Legplates of Valor](https://www.wowhead.com/forever/item=16732), about 2.2% less tank value<br>Baron Rivendare, Stratholme, about 9.3% a run | - |
| Feet | [Ash Covered Boots](https://www.wowhead.com/forever/item=18716), about 0.4% less tank value<br>dungeon, Archivist Galford, Stratholme | [Windreaver Greaves](https://www.wowhead.com/forever/item=13967), about the same as the 2nd<br>Kirtonos the Herald, Scholomance, about 18% a run | - |
| Finger | [Ring of Demonic Potency](https://www.wowhead.com/forever/item=18315), about 0.1% less tank value<br>dungeon, Alzzin the Wildshaper, Dire Maul | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about the same as the 2nd<br>quest: Blackmaw Reclamation | - |
| Finger | [Eagle's Head Signet](https://www.wowhead.com/forever/item=260217), about the same<br>quest: Blackmaw Reclamation | [Ring of Demonic Potency](https://www.wowhead.com/forever/item=18315), about the same as the 2nd<br>dungeon, Alzzin the Wildshaper, Dire Maul | - |
| Trinket | [Vigilance Charm](https://www.wowhead.com/forever/item=18370), about 0.6% less tank value<br>Immol'thar, Dire Maul, about 19% a run | [Smotts' Compass](https://www.wowhead.com/forever/item=4130), about 1.8% less tank value<br>quest: Facing Negolash | - |
| Trinket | [Vigilance Charm](https://www.wowhead.com/forever/item=18370), about 1.2% less tank value<br>Immol'thar, Dire Maul, about 19% a run | [Smotts' Compass](https://www.wowhead.com/forever/item=4130), about the same as the 2nd<br>quest: Facing Negolash | - |
| Main hand | [Bone Slicing Hatchet](https://www.wowhead.com/forever/item=18737), about the same<br>dungeon, Maleki the Pallid, Stratholme | [Mind Carver](https://www.wowhead.com/forever/item=18396), about 0.3% less tank value<br>dungeon, Prince Tortheldrin, Dire Maul | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Draconian Deflector](https://www.wowhead.com/forever/item=12602), about the same<br>General Drakkisath, Blackrock Spire, about 23% a run | [Intricately Runed Shield](https://www.wowhead.com/forever/item=18696), about 0.9% less tank value<br>Ras Frostwhisper, Scholomance, about 16% a run | - |
| Ranged/relic | not raced | not raced | - |

</details>

</details>

#### True Pre-BiS

*everything in the game now that doesn't come from a raid (world bosses and the summoned Abyssal lords of Silithus count as raids): dungeons, quests, crafts, the auction house, reputation, battleground rewards, the Tier 0.5 chain; honor-rank gear in its own line below the set.* Average item level 60.4.

<details>
<summary>The True Pre-BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Stalwart Helm](https://www.wowhead.com/forever/item=250599) | crafted, Blacksmithing | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Highlander's Lamellar Spaulders](https://www.wowhead.com/forever/item=20058) *(Alliance only)* | Tier 0.5 chain, The League of Arathor reputation | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511) | crafted, Leatherworking | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Warrior's Embrace](https://www.wowhead.com/forever/item=10845) | Tier 0.5 chain, Avatar of Hakkar, The Temple of Atal'Hakkar | [Wild Leather Armor Kit](https://www.wowhead.com/forever/item=279258) |
| Wrist | [Warder's Wristguards](https://www.wowhead.com/forever/item=250583) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Soulforge Handguards](https://www.wowhead.com/forever/item=226990) | Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Warder's Waistguard](https://www.wowhead.com/forever/item=250573) *(you need Blacksmithing)* | crafted, Blacksmithing | - |
| Legs | [Legplates of the Eternal Guardian](https://www.wowhead.com/forever/item=11927) | the Chest of the Seven, Blackrock Depths, about 25% | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Shalehusk Boots](https://www.wowhead.com/forever/item=11787) | Panzor the Invincible, Blackrock Depths, about 20% a run | [Wild Leather Armor Kit](https://www.wowhead.com/forever/item=279258) |
| Finger | [Ring of Awareness](https://www.wowhead.com/forever/item=272409) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Defender's Grip Stabilizer](https://www.wowhead.com/forever/item=272440) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Stormpike Insignia Rank 6](https://www.wowhead.com/forever/item=17904) *(Alliance only)* | reputation (Revered or Exalted), quest: The Eye of Command | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [The Immovable Object](https://www.wowhead.com/forever/item=19321) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Shield - Lesser Block](https://www.wowhead.com/forever/spell=13690) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Helm of Awareness](https://www.wowhead.com/forever/item=18313), about the same<br>Zevrim Thornhoof, Dire Maul, about 20% a run | [Enriched Thorium Helm](https://www.wowhead.com/forever/item=250597) *(you need Blacksmithing)*, about the same as the 2nd<br>crafted, Blacksmithing | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.5% less tank value<br>dungeon, Immol'thar, Dire Maul | [Pendant of Celerity](https://www.wowhead.com/forever/item=22340), about 1.1% less tank value<br>Tier 0.5 chain, Lord Valthalak, Blackrock Spire | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Stockade Pauldrons](https://www.wowhead.com/forever/item=14552), about the same<br>world drop: the auction house | **Alliance:** [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.1% less tank value<br>Baron Rivendare, Stratholme, about 14% a run | [Windserpent Scaled Cloak](https://www.wowhead.com/forever/item=284866), about the same as the 2nd<br>world drop, Arash-ethis, Feralas | Essence of Fire |
| Chest | [Deathbone Chestplate](https://www.wowhead.com/forever/item=14624), about 0.6% less tank value<br>Lord Alexei Barov, Scholomance, about 2.1% a run; Doctor Theolen Krastinov (1.5%) drops it too | [Breastplate of the Chromatic Flight](https://www.wowhead.com/forever/item=12895), about the same as the 2nd<br>quest (its turn-in comes from the auction house), quest: Breastplate of the Chromatic Flight | - |
| Wrist | *without Blacksmithing:* [Magically Sealed Bracers](https://www.wowhead.com/forever/item=18351), about 0.3% less tank value<br>Magister Kalendris, Dire Maul, about 20% a run | [Scarlet Forgemaster's Bindings](https://www.wowhead.com/forever/item=284091), about the same as the 2nd<br>world drop: the auction house, rarely listed | - |
| Hands | [Warder's Gloves](https://www.wowhead.com/forever/item=250553) *(you need Blacksmithing)*, about 0.1% less tank value<br>crafted, Blacksmithing | [Sentinel's Gloves](https://www.wowhead.com/forever/item=250552) *(you need Blacksmithing)*, about the same as the 2nd<br>crafted, Blacksmithing | - |
| Waist | *without Blacksmithing:* [Blackmaw Chain Belt](https://www.wowhead.com/forever/item=280067), about 0.1% less tank value<br>Blackmaw Behemoth, Blackmaw Hold, about 29% a run | [Belt of Valor](https://www.wowhead.com/forever/item=16736), about the same as the 2nd<br>dungeon, Blackrock Spire | - |
| Legs | [Legplates of Vigilance](https://www.wowhead.com/forever/item=22328), about 0.8% less tank value<br>Tier 0.5 chain, Stratholme | [Soulforge Legguards](https://www.wowhead.com/forever/item=226988), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Feet | [Grimy Metal Boots](https://www.wowhead.com/forever/item=18521), about 0.3% less tank value<br>King Gordok, Dire Maul, about 24% a run | [Deathbone Sabatons](https://www.wowhead.com/forever/item=14621), about the same as the 2nd<br>Lord Alexei Barov, Scholomance, about 2.8% a run; Doctor Theolen Krastinov (2.1%) drops it too | - |
| Finger | [Band of the Steadfast Hero](https://www.wowhead.com/forever/item=22331), about 0.4% less tank value<br>Tier 0.5 chain, Kormok, Scholomance | [Ezra's Seal of Authenticity](https://www.wowhead.com/forever/item=276396), about the same as the 2nd<br>Ezra Grimm, Stratholme, about 29% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.5% less tank value<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Band of the Steadfast Hero](https://www.wowhead.com/forever/item=22331), about the same as the 2nd<br>Tier 0.5 chain, Kormok, Scholomance | - |
| Trinket | **Alliance:** [The Lion Horn of Stormwind](https://www.wowhead.com/forever/item=14557), about 0.7% less tank value<br>world drop: the auction house<br>**Horde:** [Frostwolf Insignia Rank 6](https://www.wowhead.com/forever/item=17909), about 0.1% less tank value<br>reputation (Revered or Exalted), quest: The Eye of Command | **Alliance:** [Smotts' Compass](https://www.wowhead.com/forever/item=4130), about 1.1% less tank value<br>quest: Facing Negolash<br>**Horde:** [The Lion Horn of Stormwind](https://www.wowhead.com/forever/item=14557), about 0.7% less tank value<br>world drop: the auction house | - |
| Trinket | **Alliance:** [The Lion Horn of Stormwind](https://www.wowhead.com/forever/item=14557), about 0.7% less tank value<br>world drop: the auction house<br>**Horde:** [Frostwolf Insignia Rank 6](https://www.wowhead.com/forever/item=17909), about the same<br>reputation (Revered or Exalted), quest: The Eye of Command | **Alliance:** [Smotts' Compass](https://www.wowhead.com/forever/item=4130), about 1.1% less tank value<br>quest: Facing Negolash<br>**Horde:** [The Lion Horn of Stormwind](https://www.wowhead.com/forever/item=14557), about 0.7% less tank value<br>world drop: the auction house | - |
| Main hand | [Hand of Edward the Odd](https://www.wowhead.com/forever/item=2243), about the same<br>world drop: the auction house | [Blade of Necromancy](https://www.wowhead.com/forever/item=22332), about 1.1% less tank value<br>Tier 0.5 chain, Kormok, Scholomance | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Barrier Shield](https://www.wowhead.com/forever/item=18499), about 0.6% less tank value<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | [Skullflame Shield](https://www.wowhead.com/forever/item=1168), about 1.2% less tank value<br>auction house | - |
| Ranged/relic | [Libram of Law](https://www.wowhead.com/forever/item=272435), about 0.9% less tank value<br>Pix Xizzix, for Tarnished Undermine Reals | [Libram of Invocation](https://www.wowhead.com/forever/item=249442) *(you need Enchanting)*, about the same as the 2nd<br>crafted, Enchanting | - |

*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

#### True BiS

*True Pre-BiS plus raid drops. These lists were made before the raids opened on 2026-12-09, so the only raid drops in them are the Abyssal lords' of Silithus, which can't be killed yet as far as we know; the raids' loot comes with the next lists.* Average item level 60.4. Here it differs from True Pre-BiS outside the raid slots, in Hands (Heavy Thorium Gauntlets): the True BiS make chose it with its raid items in the set.

<details>
<summary>The True BiS set</summary>

| Slot | Item | Where it comes from | Enchant |
|---|---|---|---|
| Head | [Stalwart Helm](https://www.wowhead.com/forever/item=250599) | crafted, Blacksmithing | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Neck | [Talisman of Evasion](https://www.wowhead.com/forever/item=13177) | War Master Voone, Blackrock Spire, about 16% a run | [Enchant Necklace - Agility](https://www.wowhead.com/forever/item=249504) |
| Shoulders | [Highlander's Lamellar Spaulders](https://www.wowhead.com/forever/item=20058) *(Alliance only)* | Tier 0.5 chain, The League of Arathor reputation | - |
| Back | [Shifting Cloak](https://www.wowhead.com/forever/item=18511) | crafted, Leatherworking | [Enchant Cloak - Agility](https://www.wowhead.com/forever/spell=1219587) |
| Chest | [Warrior's Embrace](https://www.wowhead.com/forever/item=10845) | Tier 0.5 chain, Avatar of Hakkar, The Temple of Atal'Hakkar | [Wild Leather Armor Kit](https://www.wowhead.com/forever/item=279258) |
| Wrist | [Warder's Wristguards](https://www.wowhead.com/forever/item=250583) *(you need Blacksmithing)* | crafted, Blacksmithing | [Enchant Bracer - Superior Deflection](https://www.wowhead.com/forever/spell=1248665) |
| Hands | [Heavy Thorium Gauntlets](https://www.wowhead.com/forever/item=279264) | Tier 0.5 chain, Blacksmithing | [Enchant Gloves - Greater Agility](https://www.wowhead.com/forever/spell=20012) |
| Waist | [Warder's Waistguard](https://www.wowhead.com/forever/item=250573) *(you need Blacksmithing)* | crafted, Blacksmithing | - |
| Legs | [Legplates of the Eternal Guardian](https://www.wowhead.com/forever/item=11927) | the Chest of the Seven, Blackrock Depths, about 25% | [Arcanum of Protection](https://www.wowhead.com/forever/item=18331) |
| Feet | [Shalehusk Boots](https://www.wowhead.com/forever/item=11787) | Panzor the Invincible, Blackrock Depths, about 20% a run | [Wild Leather Armor Kit](https://www.wowhead.com/forever/item=279258) |
| Finger | [Cutthroat's Signet](https://www.wowhead.com/forever/item=272408) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Finger | [Ring of Awareness](https://www.wowhead.com/forever/item=272409) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Defender's Grip Stabilizer](https://www.wowhead.com/forever/item=272440) | Pix Xizzix, for Tarnished Undermine Reals | - |
| Trinket | [Stormpike Insignia Rank 6](https://www.wowhead.com/forever/item=17904) *(Alliance only)* | reputation (Revered or Exalted), quest: The Eye of Command | - |
| Main hand | [Sageblade](https://www.wowhead.com/forever/item=22383) | crafted, Blacksmithing | [Enchant Weapon - Agility](https://www.wowhead.com/forever/item=19445) |
| Off hand | [The Immovable Object](https://www.wowhead.com/forever/item=19321) **PvP** | battleground (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Exalted), sold by Gaelden Hammersmith (Alliance) or Grunnda Wolfheart (Horde) | [Enchant Shield - Lesser Block](https://www.wowhead.com/forever/spell=13690) |
| Ranged/relic | [Libram of Fervor](https://www.wowhead.com/forever/item=23203) | world drop: the auction house | - |

<details>
<summary>The 2nd and 3rd best, the enchants' materials, and the set's details</summary>

| Slot | 2nd best | 3rd best | Enchant materials |
|---|---|---|---|
| Head | [Helm of Awareness](https://www.wowhead.com/forever/item=18313), about the same<br>Zevrim Thornhoof, Dire Maul, about 20% a run | [Enriched Thorium Helm](https://www.wowhead.com/forever/item=250597) *(you need Blacksmithing)*, about the same as the 2nd<br>crafted, Blacksmithing | - |
| Neck | [Evil Eye Pendant](https://www.wowhead.com/forever/item=18381), about 0.5% less tank value<br>dungeon, Immol'thar, Dire Maul | [Onyxia Tooth Pendant](https://www.wowhead.com/forever/item=18404), about 1.1% less tank value<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | Sulfuric Acid x4, Magenta Dye x4 |
| Shoulders | [Stockade Pauldrons](https://www.wowhead.com/forever/item=14552), about the same<br>world drop: the auction house | **Alliance:** [Highlander's Plate Spaulders](https://www.wowhead.com/forever/item=20057) **PvP**, about the same as the 2nd<br>battleground (The League of Arathor, Exalted), The League of Arathor reputation<br>**Horde:** [Defiler's Lamellar Spaulders](https://www.wowhead.com/forever/item=20184) **PvP**, about the same as the 2nd<br>battleground (The Defilers, Exalted), The Defilers reputation | - |
| Back | [Cape of the Black Baron](https://www.wowhead.com/forever/item=13340), about 1.1% less tank value<br>Baron Rivendare, Stratholme, about 14% a run | [Windserpent Scaled Cloak](https://www.wowhead.com/forever/item=284866), about the same as the 2nd<br>world drop, Arash-ethis, Feralas | Essence of Fire |
| Chest | [Deathbone Chestplate](https://www.wowhead.com/forever/item=14624), about 0.6% less tank value<br>Lord Alexei Barov, Scholomance, about 2.1% a run; Doctor Theolen Krastinov (1.5%) drops it too | [Breastplate of the Chromatic Flight](https://www.wowhead.com/forever/item=12895), about the same as the 2nd<br>quest (its turn-in comes from the auction house), quest: Breastplate of the Chromatic Flight | - |
| Wrist | *without Blacksmithing:* [Magically Sealed Bracers](https://www.wowhead.com/forever/item=18351), about 0.3% less tank value<br>Magister Kalendris, Dire Maul, about 20% a run | [Scarlet Forgemaster's Bindings](https://www.wowhead.com/forever/item=284091), about the same as the 2nd<br>world drop: the auction house, rarely listed | - |
| Hands | [Warder's Gloves](https://www.wowhead.com/forever/item=250553) *(you need Blacksmithing)*, about 0.1% less tank value<br>crafted, Blacksmithing | [Sentinel's Gloves](https://www.wowhead.com/forever/item=250552) *(you need Blacksmithing)*, about the same as the 2nd<br>crafted, Blacksmithing | - |
| Waist | *without Blacksmithing:* [Blackmaw Chain Belt](https://www.wowhead.com/forever/item=280067), about 0.1% less tank value<br>Blackmaw Behemoth, Blackmaw Hold, about 29% a run | [Belt of Valor](https://www.wowhead.com/forever/item=16736), about the same as the 2nd<br>dungeon, Blackrock Spire | - |
| Legs | [Legplates of Vigilance](https://www.wowhead.com/forever/item=22328), about 0.8% less tank value<br>Tier 0.5 chain, Stratholme | [Soulforge Legguards](https://www.wowhead.com/forever/item=226988), about the same as the 2nd<br>Tier 0.5 chain, sold by Deliana (Alliance) or Mokvar (Horde) | - |
| Feet | [Justice Sabatons](https://www.wowhead.com/forever/item=273919), about 0.2% less tank value<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Grimy Metal Boots](https://www.wowhead.com/forever/item=18521), about the same as the 2nd<br>King Gordok, Dire Maul, about 24% a run | - |
| Finger | [Tarnished Elven Ring](https://www.wowhead.com/forever/item=18500), about 0.5% less tank value<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 33% | [Band of the Steadfast Hero](https://www.wowhead.com/forever/item=22331), about the same as the 2nd<br>Tier 0.5 chain, Kormok, Scholomance | - |
| Finger | [Band of the Steadfast Hero](https://www.wowhead.com/forever/item=22331), about 0.4% less tank value<br>Tier 0.5 chain, Kormok, Scholomance | [Ezra's Seal of Authenticity](https://www.wowhead.com/forever/item=276396), about the same as the 2nd<br>Ezra Grimm, Stratholme, about 29% a run | - |
| Trinket | [Onyxia Blood Talisman](https://www.wowhead.com/forever/item=18406), about the same<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | **Alliance:** [The Lion Horn of Stormwind](https://www.wowhead.com/forever/item=14557), about 0.7% less tank value<br>world drop: the auction house<br>**Horde:** [Frostwolf Insignia Rank 6](https://www.wowhead.com/forever/item=17909), about 0.1% less tank value<br>reputation (Revered or Exalted), quest: The Eye of Command | - |
| Trinket | [Onyxia Blood Talisman](https://www.wowhead.com/forever/item=18406), about the same<br>Onyxia's Lair, quest: Celebrating Good Times (Alliance) or For All To See (Horde) | **Alliance:** [The Lion Horn of Stormwind](https://www.wowhead.com/forever/item=14557), about 0.7% less tank value<br>world drop: the auction house<br>**Horde:** [Frostwolf Insignia Rank 6](https://www.wowhead.com/forever/item=17909), about the same as the 2nd<br>reputation (Revered or Exalted), quest: The Eye of Command | - |
| Main hand | [Hand of Edward the Odd](https://www.wowhead.com/forever/item=2243), about the same<br>world drop: the auction house | [Blade of Necromancy](https://www.wowhead.com/forever/item=22332), about 1.1% less tank value<br>Tier 0.5 chain, Kormok, Scholomance | Essence of Air x2; Timbermaw Hold, Honored |
| Off hand | [Evergreen Shield](https://www.wowhead.com/forever/item=279262), about the same<br>crafted, Blacksmithing (raid materials: Hyjal Summit and The Barrow Deeps) | [Barrier Shield](https://www.wowhead.com/forever/item=18499), about 0.6% less tank value<br>the Gordok Tribute chest, Dire Maul North (a tribute run), about 20% | - |
| Ranged/relic | [Steadfast Libram](https://www.wowhead.com/forever/item=279247), about the same<br>crafted, Enchanting (raid materials: Hyjal Summit and The Barrow Deeps) | [Libram of Law](https://www.wowhead.com/forever/item=272435), about 0.9% less tank value<br>Pix Xizzix, for Tarnished Undermine Reals | - |

*Currency: 275 Tarnished Undermine Reals.*

</details>

</details>

> **Notes on the lists**
>
> - The Immovable Object: its block value changed in the simulator's data after this page's (79 to 66): re-chosen at the next update.
> - The simulator's own Default build: 1 (+0.40% against this page's 1), level within the 0.5% the pages use.
> - 2nd and 3rd best: each is one slot swapped, the rest of the set as listed. They were measured against the sets as made on 2026-11-27 (each item's best measurement in that pass: both seeds of 12,000 fights, else one seed, else a screen of 3,000 or 1,000 fights; a forced slot's own race on two seeds); the sets have changed in three updates since, and the combined gear run measures them again. A set bonus the swap loses is in its number where the simulator plays it, and the cell says which. Tank sets are chosen on tank value (threat and damage taken) in the community simulator, with the lists' pools and rules, the set bonuses and each list taking the list below's set when that is better; not yet for tanks: no-PvP and faction sets, a check against published lists, the hit line and the effect race (the next pass).

</details>

## Consumables: raid ready

<details>
<summary>What to bring, how much each adds, and the shopping list</summary>

> **The seven core items give most of the gain.**
> Our assumption for a raid night is 4 hours and 20 boss pulls, 10 of them wipes, with every buff kept up and put back after each death, and one potion each pull.
> The counts are sized so you do not run out on a night of wipes; a clean night (3 hours, 10 pulls, no deaths) uses about 35% of them.
> The gains are tank value (threat and damage taken, weighted evenly), measured on 2026-12-12 in this page's True Pre-BiS tank set, 12,000 fights on two seeds.

### Core

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Elixir of the Mongoose | +2% crit, +25 Agility, 1 hour | +3.3% | 14 |
| Ground Scorpok Assay | +25 Agility, 1 hour | +2.6% | 14 |
| Major Mana Potion | restores mana, once a pull | +2.1% | 20 |
| Elixir of Greater Defense | +450 armor, 1 hour | +1.8% | 14 |
| Elixir of Holy Power | +40 holy damage, 1 hour | +1.5% | 14 |
| Greater Arcane Elixir | +35 spell damage, 1 hour | +1.3% | 14 |
| Lobster Stew | +28 spell damage (Well Fed), 15 min | +1.0% | 26 |

Each gain is the tank value you lose without the item, all the others on: threat and damage taken, weighted evenly. The gains do not add up.

Raced in the potion's place: Greater Stoneshield Potion, +6.2% tank value (much less damage taken, less threat). The page's set still drinks Major Mana Potion; bring Stoneshield for hard-hitting bosses. It takes the potion's place on those pulls, so the night's 20 potions can be any mix of the two.

<details>
<summary>Where they come from</summary>

- **Elixir of the Mongoose**: Alchemy.
  You can use the Elixir of the Owl, Sages, Whale or Grizzly instead. They give the same 2% crit, and only one counts.
- **Ground Scorpok Assay**: A Blasted Lands turn-in (the quests The Decisive Striker and Salt of the Scorpok). It binds when picked up.
- **Major Mana Potion**: Alchemy.
- **Elixir of Greater Defense**: Alchemy.
- **Elixir of Holy Power**: Alchemy.
- **Greater Arcane Elixir**: Alchemy.
- **Lobster Stew**: Cooking.

</details>

### Worth it

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Juju Power | +30 Strength, 30 min | +0.5% | 18 |

<details>
<summary>Where they come from</summary>

- **Juju Power**: Turn in Winterfall E'ko in Winterspring (the quest Winterfall E'ko). It binds when picked up.

</details>

### Marginal

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Juju Might | +40 attack power, +40 ranged attack power, 10 min | +0.3% | 34 |
| Gift of Arthas | +10 Shadow resistance, and a chance to weaken attackers (a proc), 30 min | +0.2% | 18 |

<details>
<summary>Where they come from</summary>

- **Juju Might**: Turn in Frostmaul E'ko in Winterspring (the quest Frostmaul E'ko). It binds when picked up.
- **Gift of Arthas**: Alchemy.

</details>

### Health

| Item | What it does | Gain (model) | Per night |
|---|---|---|---|
| Flask of the Titans | +1,200 health, 2 hours | health (not in tank value) | 2 |
| Rumsey Rum Black Label | +15 Stamina, 15 min | health (not in tank value) | 26 |
| Elixir of Lesser Fortitude | +120 health, 1 hour | health (not in tank value) | 14 |

Tank value counts threat and damage taken, not health, so these read no gain in the model. Health is what carries you through a spike the healers have not caught up with: keep them for the hard pulls.

<details>
<summary>Where they come from</summary>

- **Flask of the Titans**: Alchemy. The recipe drops from General Drakkisath in Upper Blackrock Spire, or Pix Xizzix sells it.
- **Rumsey Rum Black Label**: Fished; the auction house.
- **Elixir of Lesser Fortitude**: Alchemy (trainer recipe).

</details>

### Shopping list for one raid night

- [ ] 14 × Elixir of the Mongoose
- [ ] 14 × Ground Scorpok Assay (turn-in)
- [ ] 20 × Major Mana Potion
- [ ] 14 × Elixir of Greater Defense
- [ ] 14 × Elixir of Holy Power
- [ ] 14 × Greater Arcane Elixir
- [ ] 26 × Lobster Stew
- [ ] 18 × Juju Power (turn-in)
- [ ] 2 × Flask of the Titans
- [ ] 26 × Rumsey Rum Black Label
- [ ] 14 × Elixir of Lesser Fortitude
- [ ] Greater Stoneshield Potion for hard-hitting bosses (shares the potion cooldown)

Optional (marginal or about 0 in the model):

- [ ] 34 × Juju Might (turn-in)
- [ ] 18 × Gift of Arthas

<details>
<summary>Not in the model: raiders carry these too</summary>

| Item | When you use it |
|---|---|
| Greater Fire Protection Potion | Onyxia's Lair (her breath and the whelps' fire). It shares the potion cooldown. |
| Major Healing Potion | when a pull goes wrong. It shares the potion cooldown. |
| Free Action Potion | against stuns and roots |
| Heavy Runecloth Bandage | between pulls |
| Symbol of Kings | the Greater Blessings |

Hyjal Summit and The Barrow Deeps opened on 2026-12-09, and no fight logs are public yet. We do not yet know which protection potions they call for.
The four Natural flasks (Accuracy, Aggression, Precision, Swiftness) give +30 Stamina and 2% of one stat (hit, crit, less dodged or parried, haste) inside Mount Hyjal, Hyjal Summit and the Barrow Deeps, for 2 hours, kept through death. One flask at a time, so one takes the place of this section's flask. Not raced in our model; only the Aggression tooltip was read on Wowhead (2026-12-12).


</details>

<details>
<summary>How this was chosen</summary>

- **What was raced.** Each item was raced for its spot on tank value (threat and damage taken) in the consumable pass of 2026-11-29/30. A change that gives up a survival stat for threat is a pair, and the page keeps the survival item.
- **The gains.** Measured 2026-12-12: this page's build in its True Pre-BiS tank set, the page setting (full raid, 180 s fights, in front of the boss), 12,000 fights on seeds 1 and 2, each item taken away in turn. Tank value weighs threat per second and damage taken per second evenly (the raid-tank profile).
- **Raced against the set, not in it:**
  - Elixir of Greater Fortitude for Elixir of Lesser Fortitude: +0.1% / +0.1% (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Lesser Fortitude: +0.3% / +0.3% (seeds 1 / 2)
  - Elixir of the Phalanx for Elixir of Greater Defense: -1.8% / -1.8% (seeds 1 / 2)
  - Greater Stoneshield Potion for Major Mana Potion: +6.2% / +6.2% (seeds 1 / 2)
  - Dense Sharpening Stone added (main hand): +0.4% / +0.4% (seeds 1 / 2)
- **What was left out, and why.**
  - Explosives are an engineer's item, and never part of a page number.
- **Durations.** From the simulator's spell data for Forever. Elixir of the Mongoose, Elixir of Holy Power: 1 hour since 2026-12-11 (Blizzard's hotfix list of 11 December: every stat elixir that lasted 30 minutes; Wowhead's tooltip not yet updated).
- **Your own raid night.**
  - Per hour of raiding: 0.5 Flask of the Titans, 1 Elixir of the Mongoose, 1 Elixir of Lesser Fortitude, 1 Elixir of Holy Power, 1 Greater Arcane Elixir, 1 Elixir of Greater Defense, 2 Gift of Arthas, 4 Lobster Stew, 2 Juju Power, 6 Juju Might, 1 Ground Scorpok Assay, 4 Rumsey Rum Black Label.
  - Per boss pull: 1 Major Mana Potion.
  - Per death, to put back: 1 each of Elixir of the Mongoose, Elixir of Lesser Fortitude, Elixir of Holy Power, Greater Arcane Elixir, Elixir of Greater Defense, Gift of Arthas, Lobster Stew, Juju Power, Juju Might, Ground Scorpok Assay, Rumsey Rum Black Label.
  - A flask stays through death (Forever's flask text says so); elixirs and food do not (only the flasks say they stay).

</details>

</details>

## Other builds of this spec

<details>
<summary>The other builds of this spec, with their talent links</summary>

- [Protection — Raid tank](../research/raid/builds/protection-ml-tank.md) (0/35/16) — [open the talent tree](https://talentsforever.com/paladin/60/-05311102513301531-52233000001-12)
- [Protection (optimized)](../research/raid/builds/opt-prot-tank-raid-tank.md) (1/34/16) — [open the talent tree](https://talentsforever.com/paladin/60/01-25300132503501031-50033310001-12)

</details>

---
*Generated by `_reference/data/render_modes.py` on 2026-12-11 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71346; raid numbers: the official wowsims/forever simulator at 14ebe87 (client 1.60.1.71346)). Simulations, not in-game measurements. Spell ranks: trainer ranks only. The class books' ranks (Grimoire of Shadow Bolt X, Tome of Frostbolt XI and the like) are not in Forever on the evidence there is (2026-11-20): in Classic every one drops in the Ruins of Ahn'Qiraj, which Forever's roadmap does not have; Wowhead's Forever pages list no source for them; the simulator's own authors leave them off by default. The raids opened on 2026-12-09, after these numbers; their loot is to be checked for class books (launch checklist). Do not hand-edit.*

*Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.*

