# Preset gate at the refresh re-pin (2026-12-10, pin 14ebe8735)

What it compares: each raid pick on the pushed pages against every simulator preset of the same spec, raced fresh on the pin
(14ebe8735) in the pages' own setting: each build in its spec's True Pre-BiS set, full raid, the entry's raid rotation, 10,000
fights on seeds 1 and 2 (tanks: tank value). A preset is AHEAD when it is more than 0.5% above the pick on both seeds and passes
the rules (an entry rotation built for its spec, its signature spells); AHEAD-FAILS is ahead but breaks a rule. Read-only: no
build, rotation, set or page was written. The simulator ships no leveling presets, so the leveling picks have nothing to gate.

Result: 34 picks; 0 presets AHEAD, 0 AHEAD-FAILS; drift above 0.1% against the stored page records: 8 specs.

| Spec | Pick (entry) | Pick seeds | Best preset (entry) | Preset seeds | Gaps | Verdict |
|---|---|---|---|---|---|---|
| druid|Balance | balance-moonkin-sim-raid (balance-dps) | 872.8 / 873.5 | Moonkin (balance-dps) | 872.8 / 873.5 | +0.00% / +0.00% | within |
| druid|Feral Combat | feral-combat-open-raid (feral-cat-dps) | 1030.9 / 1030.7 | Cat (feral-cat-dps) | 1018.6 / 1018.6 | -1.20% / -1.18% | within |
| druid|Feral Combat (tank) | feral-combat-bear-preset-tank (feral-bear-tank) | 1.9852 / 1.9862 | Hybrid (feral-bear-tank) | 1.9418 / 1.9409 | -2.18% / -2.28% | within |
| hunter|Beast Mastery | beast-mastery-ml-raid (bm-raid) | 975.8 / 975.9 | BM (bm-raid) | 969.1 / 969.2 | -0.69% / -0.69% | within |
| hunter|Hybrid Beast Mastery/Marksmanship | beast-marks-ml-raid (bm-raid) | 975.5 / 975.4 | no preset of this spec | | | - |
| hunter|Hybrid Beast Mastery/Survival | beast-survival-sv-melee-preset-raid (survival-pet-raid) | 990.3 / 989.8 | SV Melee (survival-pet-raid) | 990.3 / 989.8 | +0.00% / +0.00% | within |
| hunter|Marksmanship | marksmanship-ml-raid (mm-raid) | 1004.0 / 1003.8 | MM (mm-raid) | 986.1 / 986.3 | -1.79% / -1.75% | within |
| hunter|Survival | survival-raptor-raid (survival-pet-raid) | 1001.1 / 1001.3 | no preset of this spec | | | - |
| mage|Arcane | arcane-fire-raid (arcane-dps) | 920.3 / 920.7 | Arcane Fire (arcane-dps) | 920.3 / 920.7 | +0.00% / +0.00% | within |
| mage|Fire | fire-open-raid (fire-raid) | 945.1 / 945.2 | Fire (fire-raid) | 944.9 / 944.6 | -0.02% / -0.06% | within |
| mage|Frost | frost-ml-raid (frost-raid) | 853.6 / 853.7 | Frost Med (frost-raid) | 846.7 / 847.3 | -0.80% / -0.74% | within |
| mage|Hybrid Arcane/Frost | arcane-frost-open-raid (arcane-frost-raid) | 761.9 / 761.7 | no preset of this spec | | | - |
| mage|Hybrid Fire/Frost | frostfire-ffb-raid (frostfire-raid) | 870.7 / 870.6 | FFB (frostfire-raid) | 870.7 / 870.6 | +0.00% / +0.00% | within |
| paladin|Hybrid Holy/Retribution | shockadin-holy-shock-raid (shockadin-raid) | 915.8 / 916.4 | no preset of this spec | | | - |
| paladin|Hybrid Protection/Retribution | prot-ret-ml-raid (ret-dps) | 800.8 / 800.9 | no preset of this spec | | | - |
| paladin|Protection (tank) | prot-tank (prot-tank) | 1.0003 / 1.0003 | Default (prot-tank) | 1.0039 / 1.0047 | +0.36% / +0.44% | within |
| paladin|Retribution | retribution-unsealed-wrath-raid (ret-dps) | 936.8 / 937.8 | Unsealed Wrath (ret-dps) | 940.4 / 941.6 | +0.39% / +0.40% | within |
| priest|Hybrid Discipline/Holy | smite-open-raid (smite-dps) | 677.4 / 677.8 | no preset of this spec | | | - |
| priest|Shadow | shadow-ml-raid (shadow-dps) | 920.2 / 920.7 | Standard (shadow-dps) | 913.4 / 913.7 | -0.74% / -0.76% | within |
| rogue|Assassination | assassination-open-raid (assassination-raid) | 1067.6 / 1068.4 | Asn Muti (assassination-raid) | 1065.7 / 1065.3 | -0.18% / -0.29% | within |
| rogue|Combat | combat-venom-preset-raid (combat-swords-raid) | 1036.9 / 1037.7 | Combat Venom (combat-swords-raid) | 1036.9 / 1037.7 | +0.00% / +0.00% | within |
| rogue|Hybrid Assassination/Combat | daggers-split-open-raid (combat-daggers-raid) | 995.5 / 995.9 | no preset of this spec | | | - |
| rogue|Hybrid Assassination/Subtlety | hybrid-assassination-subtlety-open-raid (subtlety-raid) | 1060.9 / 1061.0 | Hemo Seal Fate (combat-swords-raid) | 1062.6 / 1062.7 | +0.17% / +0.16% | within: rotation of Combat, not Hybrid Assassination/Subtlety's |
| rogue|Subtlety | subtlety-ml-raid (subtlety-raid) | 1127.0 / 1127.7 | Death Mark with Slice (combat-daggers-raid) | 1090.1 / 1089.4 | -3.28% / -3.40% | within: rotation of Combat, not Subtlety's |
| shaman|Elemental | opt-elemental-dps-raid-dps (elemental-dps) | 865.5 / 865.2 | Standard (elemental-dps) | 865.3 / 865.6 | -0.03% / +0.05% | within |
| shaman|Enhancement | enhancement-open-raid (enhancement-dps) | 1039.1 / 1039.3 | Standard (enhancement-dps) | 1018.7 / 1018.2 | -1.97% / -2.03% | within |
| shaman|Hybrid Elemental/Enhancement | elemental-enhancement-ml-raid (enhancement-dps) | 998.1 / 998.8 | no preset of this spec | | | - |
| warlock|Affliction | affliction-wrack-raid (affliction-wrack-raid) | 986.7 / 987.5 | Aff (Wrack) (affliction-wrack-raid) | 986.7 / 987.5 | +0.00% / +0.00% | within |
| warlock|Demonology | demonology-ml-raid (demonology-raid) | 982.2 / 984.0 | Demo (Shadow Brand) (demonology-raid) | 982.2 / 984.0 | +0.00% / +0.00% | within |
| warlock|Destruction | destruction-succubus-raid (destro-raid) | 939.5 / 940.1 | Destro (destro-raid) | 939.5 / 940.1 | +0.00% / +0.00% | within |
| warlock|Hybrid Affliction/Destruction | opt-affliction-raid-raid-dps (affliction-raid) | 860.5 / 861.4 | no preset of this spec | | | - |
| warrior|Arms | arms-battle-raid (arms-battle-raid) | 949.1 / 948.9 | Arms (arms-battle-raid) | 952.1 / 952.1 | +0.31% / +0.33% | within |
| warrior|Fury | fury-dual-wield-open-raid (fury-dw-raid) | 992.4 / 993.0 | Fury (fury-dw-raid) | 989.6 / 989.5 | -0.29% / -0.35% | within |
| warrior|Protection (tank) | protection-ml-tank (prot-tank) | 1.0233 / 1.0239 | Balanced (prot-tank) | 1.0149 / 1.0131 | -0.82% / -1.05% | within |

## Drift against the stored page records (above 0.1%)

- hunter|Beast Mastery: pick beast-mastery-ml-raid +1.23% (stored 963.96, fresh 975.82)
- hunter|Hybrid Beast Mastery/Marksmanship: pick beast-marks-ml-raid +1.17% (stored 964.21, fresh 975.46)
- hunter|Hybrid Beast Mastery/Survival: pick beast-survival-sv-melee-preset-raid +0.61% (stored 984.08, fresh 990.06)
- hunter|Marksmanship: pick marksmanship-ml-raid +1.05% (stored 993.47, fresh 1003.91)
- hunter|Survival: pick survival-raptor-raid +0.62% (stored 995.0, fresh 1001.21)
- warlock|Demonology: pick demonology-ml-raid -1.09% (stored 993.91, fresh 983.08)
- warlock|Destruction: pick destruction-succubus-raid -1.03% (stored 949.63, fresh 939.82)
- warlock|Hybrid Affliction/Destruction: pick opt-affliction-raid-raid-dps -1.10% (stored 870.52, fresh 860.94)
