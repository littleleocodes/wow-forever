# Tier list: raid damage, healing and tanking

Every spec of every class, by the build its raid page recommends. Tiers by how far each spec is behind the best of its role: **S** within 3% of the best, **A** within 10% of the best, **B** within 20% of the best, **C** more than 20% behind. Differences under 2-3% are a tie in these simulations, so the order inside a tier means little. Leveling is not tiered here: each class page ranks its specs for leveling.

## Damage

DPS in a full raid: a 3-minute fight against a raid boss with every raid buff and debuff up, phase-1 gear from one item pool for every spec, racials off. The community's combat simulator (the official wowsims/forever simulator at 9d41fb0 (client 1.60.1.71309)) with this project's patches and tuned rotations: a model of the beta, not a measurement in the game. Patches that move whole classes (from Forever's client and community numbers, `_reference/data/raidsim/patches/README.md`): hunter pets scale with the hunter's gear and warlock demons with the warlock's (Forever's client numbers), and a pet's swing follows the official simulator's own rule since 2026-11-19. The boss is a Beast (a creature type no worn item names, so no item's bonus against a type counts; the page runs of 2026-12-08), which hunters' Track Beasts and Improved Tracking count. Pet scaling is the largest difference from MythicSim's tier list (its engine gives pets nothing from the hunter; [our comparison](_reference/mythicsim-comparison.md)), which also ranks in dungeon gear without trinkets.

| Tier | Spec | Build | Full raid DPS | Behind the best |
|---|---|---|---|---|
| **S** | [Rogue: Subtlety](rogue/raid/subtlety.md) | 12/8/31 | 1127 | best |
| **A** | [Rogue: Assassination](rogue/raid/assassination.md) | 31/19/1 | 1068 | 5.3% |
| **A** | [Rogue: Assassination-Subtlety](rogue/raid/hybrid-assassination-subtlety.md) | 27/2/22 | 1061 | 5.9% |
| **A** | [Shaman: Enhancement](shaman/raid/enhancement.md) | 18/31/2 | 1039 | 7.8% |
| **A** | [Rogue: Combat](rogue/raid/combat.md) | 21/30/0 | 1037 | 8.0% |
| **A** | [Druid: Feral Combat](druid/raid/feral-combat.md) | 9/32/10 | 1031 | 8.6% |
| **B** | [Shaman: Elemental-Enhancement](shaman/raid/elemental-enhancement.md) | 17/29/5 | 998 | 11.4% |
| **B** | [Rogue: Daggers (split)](rogue/raid/daggers-split.md) | 29/22/0 | 996 | 11.7% |
| **B** | [Hunter: Survival](hunter/raid/survival.md) | 16/4/31 | 995 | 11.7% |
| **B** | [Warlock: Demonology](warlock/raid/demonology.md) | 2/31/18 | 994 | 11.8% |
| **B** | [Hunter: Marksmanship](hunter/raid/marksmanship.md) | 7/39/5 | 993 | 11.9% |
| **B** | [Warrior: Fury](warrior/raid/fury.md) | 17/32/2 | 993 | 11.9% |
| **B** | [Warlock: Affliction](warlock/raid/affliction.md) | 35/11/5 | 987 | 12.4% |
| **B** | [Hunter: Beast-Survival](hunter/raid/beast-survival.md) | 16/10/25 | 984 | 12.7% |
| **B** | [Hunter: Beast-Marks](hunter/raid/beast-marks.md) | 27/22/2 | 964 | 14.5% |
| **B** | [Hunter: Beast Mastery](hunter/raid/beast-mastery.md) | 31/20/0 | 964 | 14.5% |
| **B** | [Warlock: Destruction](warlock/raid/destruction.md) | 18/0/33 | 950 | 15.8% |
| **B** | [Warrior: Arms](warrior/raid/arms.md) | 32/19/0 | 949 | 15.8% |
| **B** | [Mage: Fire](mage/raid/fire.md) | 17/31/3 | 945 | 16.2% |
| **B** | [Paladin: Retribution](paladin/raid/retribution.md) | 14/6/31 | 937 | 16.9% |
| **B** | [Mage: Arcane](mage/raid/arcane.md) | 32/16/3 | 921 | 18.4% |
| **B** | [Priest: Shadow](priest/raid/shadow.md) | 16/0/35 | 920 | 18.4% |
| **B** | [Paladin: Shockadin](paladin/raid/shockadin.md) | 23/0/28 | 916 | 18.7% |
| **C** | [Druid: Balance](druid/raid/balance.md) | 34/0/17 | 873 | 22.5% |
| **C** | [Mage: Frostfire](mage/raid/frostfire.md) | 0/29/22 | 871 | 22.8% |
| **C** | [Warlock: Shadow Bolt hybrid](warlock/raid/shadow-bolt-hybrid.md) | 30/0/21 | 871 | 22.8% |
| **C** | [Shaman: Elemental](shaman/raid/elemental.md) | 31/11/9 | 865 | 23.2% |
| **C** | [Mage: Frost](mage/raid/frost.md) | 17/2/32 | 854 | 24.3% |
| **C** | [Paladin: Prot-Ret](paladin/raid/prot-ret.md) | 10/12/29 | 801 | 29.0% |
| **C** | [Mage: Arcane-Frost](mage/raid/arcane-frost.md) | 28/10/13 | 762 | 32.4% |
| **C** | [Priest: Smite](priest/raid/smite.md) | 17/17/17 | 678 | 39.9% |

> **Hunter:** Hunter's Mark is modelled at +60 ranged attack power; the game's rank 4 gives +90 since client 71309. The hunter numbers here are low by about 0.7% for the ranged builds (Marksmanship, Beast Mastery, Beast-Marks) and about 0.2% for the melee ones (Survival, Beast-Survival), measured once (+30 ranged attack power on the hunter, the page setting, 10,000 fights, seed 1); re-raced next. With it, Marksmanship (about 1001) would read above Survival (about 997): the two swap places; the order here stays until the re-race. No hunter row crosses a tier line with it.

## Healing

Healing capacity in this project's healer lab: how much of the lab's standard raid damage the healer keeps one group (a tank and four raid members) alive through for five minutes, in 90% of the runs. Healers are in no community simulator; the lab is a model of stated assumptions (`_reference/data/heallab/tables.py`), the same group, damage and fight for every class. Real raids spread damage differently and value utility (dispels, buffs, battle resurrection) the lab does not count.

| Tier | Spec | Build | Capacity | Behind the best |
|---|---|---|---|---|
| **S** | [Druid: Restoration](druid/raid/restoration.md) | 11/0/40 | 0.70 | best |
| **S** | [Priest: Holy](priest/raid/holy.md) | 22/29/0 | 0.69 | 1.2% |
| **S** | [Shaman: Restoration](shaman/raid/restoration.md) | 0/10/41 | 0.69 | 1.7% |
| **A** | [Priest: Discipline](priest/raid/discipline.md) | 29/22/0 | 0.65 | 7.6% |
| **A** | [Paladin: Holy](paladin/raid/holy.md) | 32/5/14 | 0.64 | 9.1% |

## Tanking

Not tiered: each tank's tank value is measured against its own class's hand-made build, and each tank plays in its own gear set, so the numbers do not compare across classes. Threat and damage taken per second below are in a full raid against a raid boss (the community simulator, with this project's patches: Bear Form's threat is our +50% patch).

| Spec | Build | Threat per second | Damage taken per second | Tank value (own class's hand draft = 1.00) |
|---|---|---|---|---|
| [Druid: Feral Combat](druid/raid/feral-combat.md) | 9/32/10 | 2555 | 428 | 1.99 |
| [Paladin: Protection](paladin/raid/protection.md) | 0/33/18 | 1461 | 184 | 1.00 |
| [Warrior: Protection](warrior/raid/protection.md) | 17/3/31 | 1790 | 245 | 1.02 |

## Race

The tiers above run with racials off. With them on, the race matters by this much in a full raid (the community simulator's Forever racials, the spec's simulator entry with its best build, two seeds; [every race and setting](_reference/race-sweep.md)). Weapon racials count only with the weapon type of the spec's gear set.

| Spec | Best race | Worst race behind it |
|---|---|---|
| [Rogue: Subtlety](rogue/raid/subtlety.md) | Skyborne (Windshaper) | 6.4% (Dwarf) |
| [Rogue: Assassination](rogue/raid/assassination.md) | Skyborne (Windshaper) | 6.3% (Dwarf) |
| [Rogue: Assassination-Subtlety](rogue/raid/hybrid-assassination-subtlety.md) | Skyborne (Windshaper) | 6.4% (Dwarf) |
| [Shaman: Enhancement](shaman/raid/enhancement.md) | Skyborne (Windshaper) | 6.2% (Troll) |
| [Rogue: Combat](rogue/raid/combat.md) | Skyborne (Windshaper) | 6.7% (Dwarf) |
| [Druid: Feral Combat](druid/raid/feral-combat.md) | Skyborne (Windshaper) | 5.0% (Night Elf) |
| [Shaman: Elemental-Enhancement](shaman/raid/elemental-enhancement.md) | Skyborne (Windshaper) | 6.2% (Troll) |
| [Rogue: Daggers (split)](rogue/raid/daggers-split.md) | Skyborne (Windshaper) | 6.4% (Dwarf) |
| [Warlock: Demonology](warlock/raid/demonology.md) | Human | 1.8% (Troll) |
| [Hunter: Marksmanship](hunter/raid/marksmanship.md) | Skyborne (Windshaper) | 4.5% (Dwarf) |
| [Warrior: Fury](warrior/raid/fury.md) | Skyborne (Windshaper) | 6.7% (Dwarf) |
| [Hunter: Beast-Marks](hunter/raid/beast-marks.md) | Skyborne (Windshaper) | 4.9% (Dwarf) |
| [Hunter: Beast Mastery](hunter/raid/beast-mastery.md) | Skyborne (Windshaper) | 4.9% (Dwarf) |
| [Warrior: Arms](warrior/raid/arms.md) | Skyborne (Windshaper) | 6.1% (Gnome) |
| [Mage: Fire](mage/raid/fire.md) | Skyborne (High Order) | 6.8% (Troll) |
| [Paladin: Retribution](paladin/raid/retribution.md) | Human | 0.7% (Undead) |
| [Mage: Arcane](mage/raid/arcane.md) | Skyborne (High Order) | 5.6% (Troll) |
| [Priest: Shadow](priest/raid/shadow.md) | Human | 1.7% (Dwarf) |
| [Paladin: Shockadin](paladin/raid/shockadin.md) | Human | 0.6% (Dwarf) |
| [Druid: Balance](druid/raid/balance.md) | Skyborne (Windshaper) | 6.2% (Night Elf) |
| [Mage: Frostfire](mage/raid/frostfire.md) | Skyborne (High Order) | 4.8% (Troll) |
| [Warlock: Shadow Bolt hybrid](warlock/raid/shadow-bolt-hybrid.md) | Human | 2.0% (Troll) |
| [Shaman: Elemental](shaman/raid/elemental.md) | Skyborne (Windshaper) | 6.8% (Dwarf) |
| [Mage: Frost](mage/raid/frost.md) | Skyborne (High Order) | 7.1% (Troll) |
| [Paladin: Prot-Ret](paladin/raid/prot-ret.md) | Human | 0.7% (Undead) |
| [Priest: Smite](priest/raid/smite.md) | Undead | 1.1% (Dwarf) |

## Trinkets

The trinket pair in each spec's own gear sets (damage specs and tanks: raced in the community simulator; healers: by the healer lab's stat weights). Each opens its Wowhead page.

| Spec | True Pre-BiS | True BiS |
|---|---|---|
| [Druid: Balance](druid/raid/balance.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) |
| [Druid: Feral Combat](druid/raid/feral-combat.md) | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965), [Behemoth Bones](https://www.wowhead.com/forever/item=280065) | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965), [Behemoth Bones](https://www.wowhead.com/forever/item=280065) |
| [Druid: Feral Combat](druid/raid/feral-combat.md) (tank) | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), [Rune of the Guard Captain](https://www.wowhead.com/forever/item=19120) |
| [Druid: Restoration](druid/raid/restoration.md) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Ankh of Life](https://www.wowhead.com/forever/item=1713) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Ankh of Life](https://www.wowhead.com/forever/item=1713) |
| [Hunter: Beast Mastery](hunter/raid/beast-mastery.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) |
| [Hunter: Beast-Marks](hunter/raid/beast-marks.md) | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) |
| [Hunter: Beast-Survival](hunter/raid/beast-survival.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) |
| [Hunter: Marksmanship](hunter/raid/marksmanship.md) | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) |
| [Hunter: Survival](hunter/raid/survival.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Highborne Research Tablet](https://www.wowhead.com/forever/item=260205) |
| [Mage: Arcane](mage/raid/arcane.md) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) |
| [Mage: Fire](mage/raid/fire.md) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) |
| [Mage: Frost](mage/raid/frost.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Frozen Heart of the Mountain](https://www.wowhead.com/forever/item=249469) |
| [Mage: Arcane-Frost](mage/raid/arcane-frost.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) |
| [Mage: Frostfire](mage/raid/frostfire.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) |
| [Paladin: Holy](paladin/raid/holy.md) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) |
| [Paladin: Shockadin](paladin/raid/shockadin.md) | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), [Blackhand's Breadth](https://www.wowhead.com/forever/item=13965) |
| [Paladin: Prot-Ret](paladin/raid/prot-ret.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Paladin: Protection](paladin/raid/protection.md) (tank) | [Defender's Grip Stabilizer](https://www.wowhead.com/forever/item=272440), [Stormpike Insignia Rank 6](https://www.wowhead.com/forever/item=17904) | [Defender's Grip Stabilizer](https://www.wowhead.com/forever/item=272440), [Stormpike Insignia Rank 6](https://www.wowhead.com/forever/item=17904) |
| [Paladin: Retribution](paladin/raid/retribution.md) | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) |
| [Priest: Discipline](priest/raid/discipline.md) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) |
| [Priest: Holy](priest/raid/holy.md) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) |
| [Priest: Smite](priest/raid/smite.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Briarwood Reed](https://www.wowhead.com/forever/item=12930) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Briarwood Reed](https://www.wowhead.com/forever/item=12930) |
| [Priest: Shadow](priest/raid/shadow.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) |
| [Rogue: Assassination](rogue/raid/assassination.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Rogue: Combat](rogue/raid/combat.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Rogue: Daggers (split)](rogue/raid/daggers-split.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Rogue: Assassination-Subtlety](rogue/raid/hybrid-assassination-subtlety.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Rogue: Subtlety](rogue/raid/subtlety.md) | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) |
| [Shaman: Elemental](shaman/raid/elemental.md) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) |
| [Shaman: Enhancement](shaman/raid/enhancement.md) | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Shaman: Elemental-Enhancement](shaman/raid/elemental-enhancement.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Shaman: Restoration](shaman/raid/restoration.md) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) | [Burst of Knowledge](https://www.wowhead.com/forever/item=11832), [Mindtap Talisman](https://www.wowhead.com/forever/item=18371) |
| [Warlock: Affliction](warlock/raid/affliction.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18467) |
| [Warlock: Demonology](warlock/raid/demonology.md) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) |
| [Warlock: Destruction](warlock/raid/destruction.md) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) | [Weakness Analyzer](https://www.wowhead.com/forever/item=272438), [Eye of the Beast](https://www.wowhead.com/forever/item=13968) |
| [Warlock: Shadow Bolt hybrid](warlock/raid/shadow-bolt-hybrid.md) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) | [Eye of the Beast](https://www.wowhead.com/forever/item=13968), [Weakness Analyzer](https://www.wowhead.com/forever/item=272438) |
| [Warrior: Arms](warrior/raid/arms.md) | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) | [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289), [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321) |
| [Warrior: Fury](warrior/raid/fury.md) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) | [Heart of Wyrmthalak](https://www.wowhead.com/forever/item=22321), [Darkmoon Card: Maelstrom](https://www.wowhead.com/forever/item=19289) |
| [Warrior: Protection](warrior/raid/protection.md) (tank) | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), [Royal Seal of Eldre'Thalas](https://www.wowhead.com/forever/item=18466) | [Adaptive Combat Assistant](https://www.wowhead.com/forever/item=272437), [Arena Grand Master](https://www.wowhead.com/forever/item=19024) |

---
*Generated by `_reference/data/render_tier_list.py` on 2026-12-09 from the pages' own picks and numbers (talent and spell data: client build 1.60.1.71309; raid numbers: wowsims/forever at 9d41fb0 (client 71309)). Simulations, not in-game measurements. Do not hand-edit.*

