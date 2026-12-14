# Preset gate at the re-pin of 2026-12-14 (pin 3e9640d89)

What it compares: each raid pick on the pushed pages against every simulator preset of the same spec, raced fresh on the pin
(3e9640d89) in the pages' own setting: each build in its spec's True Pre-BiS set, full raid, the entry's raid rotation, 10,000
fights on seeds 1 and 2 (tanks: tank value). A preset is AHEAD when it is more than 0.5% above the pick on both seeds and passes
the rules (an entry rotation built for its spec, its signature spells); AHEAD-FAILS is ahead but breaks a rule. Read-only: no
build, rotation, set or page was written. The simulator ships no leveling presets, so the leveling picks have nothing to gate.

Result: 34 picks; 0 presets AHEAD, 0 AHEAD-FAILS; drift above 0.1% against the stored page records: 6 specs.

| Spec | Pick (entry) | Pick seeds | Best preset (entry) | Preset seeds | Gaps | Verdict |
|---|---|---|---|---|---|---|
| druid|Balance | balance-moonkin-sim-raid (balance-dps) | 872.5 / 872.2 | Moonkin (balance-dps) | 872.5 / 872.2 | +0.00% / +0.00% | within |
| druid|Feral Combat | feral-combat-open-raid (feral-cat-dps) | 1030.4 / 1030.4 | Cat (feral-cat-dps) | 1019.1 / 1018.8 | -1.10% / -1.12% | within |
| druid|Feral Combat (tank) | feral-combat-bear-preset-tank (feral-bear-tank) | 2.0017 / 2.0018 | Hybrid (feral-bear-tank) | 1.9604 / 1.9598 | -2.06% / -2.10% | within |
| hunter|Beast Mastery | beast-mastery-ml-raid (bm-raid) | 975.8 / 976.1 | BM (bm-raid) | 969.1 / 969.4 | -0.69% / -0.69% | within |
| hunter|Hybrid Beast Mastery/Marksmanship | beast-marks-ml-raid (bm-raid) | 975.9 / 975.4 | no preset of this spec | | | - |
| hunter|Hybrid Beast Mastery/Survival | beast-survival-sv-melee-preset-raid (survival-pet-raid) | 995.4 / 995.3 | SV Melee (survival-pet-raid) | 995.4 / 995.3 | +0.00% / +0.00% | within |
| hunter|Marksmanship | marksmanship-ml-raid (mm-raid) | 1003.6 / 1004.3 | MM (mm-raid) | 986.1 / 986.5 | -1.75% / -1.78% | within |
| hunter|Survival | survival-raptor-raid (survival-pet-raid) | 1000.7 / 1001.4 | no preset of this spec | | | - |
| mage|Arcane | arcane-fire-raid (arcane-dps) | 919.0 / 920.8 | Arcane Fire (arcane-dps) | 919.0 / 920.8 | +0.00% / +0.00% | within |
| mage|Fire | fire-open-raid (fire-raid) | 945.1 / 945.6 | Fire (fire-raid) | 944.5 / 945.0 | -0.06% / -0.07% | within |
| mage|Frost | frost-ml-raid (frost-raid) | 853.8 / 853.8 | Frost Med (frost-raid) | 847.2 / 847.0 | -0.77% / -0.80% | within |
| mage|Hybrid Arcane/Frost | arcane-frost-open-raid (arcane-frost-raid) | 762.0 / 761.7 | no preset of this spec | | | - |
| mage|Hybrid Fire/Frost | frostfire-ffb-raid (frostfire-raid) | 878.1 / 878.2 | FFB (frostfire-raid) | 878.1 / 878.2 | +0.00% / +0.00% | within |
| paladin|Hybrid Holy/Retribution | shockadin-holy-shock-raid (shockadin-raid) | 919.0 / 919.5 | no preset of this spec | | | - |
| paladin|Hybrid Protection/Retribution | prot-ret-ml-raid (ret-dps) | 799.6 / 799.8 | no preset of this spec | | | - |
| paladin|Protection (tank) | prot-tank (prot-tank) | 0.9998 / 1.0013 | Default (prot-tank) | 1.0034 / 1.0039 | +0.36% / +0.26% | within |
| paladin|Retribution | retribution-unsealed-wrath-raid (ret-dps) | 942.5 / 941.8 | Unsealed Wrath (ret-dps) | 944.7 / 944.8 | +0.23% / +0.31% | within |
| priest|Hybrid Discipline/Holy | smite-open-raid (smite-dps) | 677.5 / 677.5 | no preset of this spec | | | - |
| priest|Shadow | shadow-ml-raid (shadow-dps) | 920.2 / 920.1 | Standard (shadow-dps) | 913.9 / 913.7 | -0.68% / -0.69% | within |
| rogue|Assassination | assassination-open-raid (assassination-raid) | 1066.9 / 1068.7 | Asn Muti (assassination-raid) | 1065.7 / 1065.5 | -0.12% / -0.30% | within |
| rogue|Combat | combat-venom-preset-raid (combat-swords-raid) | 1036.9 / 1037.0 | Combat Venom (combat-swords-raid) | 1036.9 / 1037.0 | +0.00% / +0.00% | within |
| rogue|Hybrid Assassination/Combat | daggers-split-open-raid (combat-daggers-raid) | 995.5 / 995.9 | no preset of this spec | | | - |
| rogue|Hybrid Assassination/Subtlety | hybrid-assassination-subtlety-open-raid (subtlety-raid) | 1061.4 / 1060.8 | Hemo Seal Fate (combat-swords-raid) | 1063.2 / 1062.8 | +0.17% / +0.18% | within: rotation of Combat, not Hybrid Assassination/Subtlety's |
| rogue|Subtlety | subtlety-ml-raid (subtlety-raid) | 1127.2 / 1127.4 | Death Mark with Slice (combat-daggers-raid) | 1089.6 / 1090.2 | -3.33% / -3.30% | within: rotation of Combat, not Subtlety's |
| shaman|Elemental | opt-elemental-dps-raid-dps (elemental-dps) | 866.6 / 866.1 | Standard (elemental-dps) | 866.1 / 866.1 | -0.06% / +0.00% | within |
| shaman|Enhancement | enhancement-open-raid (enhancement-dps) | 1040.5 / 1040.5 | Standard (enhancement-dps) | 1017.9 / 1019.2 | -2.16% / -2.05% | within |
| shaman|Hybrid Elemental/Enhancement | elemental-enhancement-ml-raid (enhancement-dps) | 1002.2 / 1003.2 | no preset of this spec | | | - |
| warlock|Affliction | affliction-wrack-raid (affliction-wrack-raid) | 987.3 / 987.7 | Aff (Wrack) (affliction-wrack-raid) | 987.3 / 987.7 | +0.00% / +0.00% | within |
| warlock|Demonology | demonology-ml-raid (demonology-raid) | 982.8 / 983.6 | Demo (Shadow Brand) (demonology-raid) | 982.8 / 983.6 | +0.00% / +0.00% | within |
| warlock|Destruction | destruction-succubus-raid (destro-raid) | 941.3 / 941.5 | Destro (destro-raid) | 941.3 / 941.5 | +0.00% / +0.00% | within |
| warlock|Hybrid Affliction/Destruction | opt-affliction-raid-raid-dps (affliction-raid) | 859.6 / 860.5 | no preset of this spec | | | - |
| warrior|Arms | arms-battle-raid (arms-battle-raid) | 947.1 / 946.9 | Arms (arms-battle-raid) | 948.5 / 948.0 | +0.15% / +0.11% | within |
| warrior|Fury | fury-dual-wield-open-raid (fury-dw-raid) | 994.2 / 992.9 | Fury (fury-dw-raid) | 989.8 / 989.9 | -0.44% / -0.31% | within |
| warrior|Protection (tank) | protection-ml-tank (prot-tank) | 1.0244 / 1.0241 | Balanced (prot-tank) | 1.0154 / 1.0139 | -0.88% / -1.00% | within |

## Drift against the stored page records (above 0.1%)

- druid|Feral Combat (tank): pick feral-combat-bear-preset-tank +0.24% (stored 1.99695, fresh 2.00)
- paladin|Hybrid Protection/Retribution: pick prot-ret-ml-raid -0.14% (stored 800.83, fresh 799.70)
- paladin|Retribution: pick retribution-unsealed-wrath-raid -0.12% (stored 943.29, fresh 942.17)
- shaman|Enhancement: pick enhancement-open-raid +0.12% (stored 1039.23, fresh 1040.46)
- warlock|Hybrid Affliction/Destruction: pick opt-affliction-raid-raid-dps -0.10% (stored 860.94, fresh 860.05)
- warrior|Arms: pick arms-battle-raid -0.18% (stored 948.67, fresh 946.99)
