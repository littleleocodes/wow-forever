# Upstream parity at the re-pin of 2026-12-14 (pin 3e9640d89)

What it compares: for each raid entry, our raid rotation against the official simulator's own rotations of that tree, each
crossed with our builds and the simulator's preset builds (and its option sets where it ships them), full raid, the entry's gear,
the same fights, 10,000 fights on seeds 1 and 2, on the pin 3e9640d89. An arm is rotation|build or rotation|options|build. A
break is an arm with any upstream part more than 0.5% above our best all-ours arm on both seeds (tanks: tank value). Read-only:
the races ran in a separate worktree; nothing in the main tree was written.

Result: 21 entries, 33 breaks; all 33 are in entries that hold no page pick (research entries), so none is a fault in a pushed page.

Not raced here, level with upstream by construction: Destruction (destro-raid) and Affliction (affliction-wrack-raid) run
the simulator's own build files (rotation, talents, options), and Balance (balance-dps) runs the simulator's Moonkin preset
under the simulator's own rotation (apls/druid/upstream/balance-default.apl.json); the preset gate shows the pick and the preset
at the same numbers on both seeds (872.8 / 873.5). No parity config: the priest, rogue, shaman and warrior damage entries
(the parity tools hold no config for them; upstream ships no rotation for the priest and the shaman), as after the 2026-11-24 push.

A break matters for the pushed pages only in an entry that holds a page's pick (the last column); the other entries are
research entries (alternatives, older families).

| Class | Entry | Our best arm | Seeds | Best upstream arm | Seeds | Gaps | Page picks here |
|---|---|---|---|---|---|---|---|
| druid | feral-cat-dps | ours|feral-combat-open-raid | 957.2 / 957.0 | adaptive|feral-combat-open-raid | 957.2 / 957.0 | +0.00% / +0.00% | Feral Combat: feral-combat-open-raid |
| mage | arcane-dps | ours|arcane-fire-raid | 859.8 / 859.6 | arcaneFireFill|arcane-fire-raid | 859.8 / 859.6 | +0.00% / +0.00% | Arcane: arcane-fire-raid |
| mage | fire-raid | ours|fire-open-raid | 885.8 / 886.3 | deepFire|fire-open-raid | 880.6 / 880.1 | -0.58% / -0.70% | Fire: fire-open-raid |
| mage | frost-raid | ours|frost-ml-raid | 801.0 / 800.6 | frost|frost-ml-raid | 801.0 / 800.6 | +0.00% / +0.00% | Frost: frost-ml-raid |
| mage | frostfire-raid | ours|frostfire-ffb-raid | 803.0 / 803.8 | ffb|frostfire-ffb-raid | 803.0 / 803.8 | +0.00% / +0.00% | Hybrid Fire/Frost: frostfire-ffb-raid |
| hunter | bm-raid | ours|ours|beast-mastery-ml-raid | 902.5 / 902.2 | turret_hawk|ours|beast-mastery-ml-raid | 902.5 / 902.2 | +0.00% / +0.00% | Beast Mastery: beast-mastery-ml-raid; Hybrid Beast Mastery/Marksmanship: beast-marks-ml-raid |
| hunter | melee-dps | ours|ours|melee-survival-raid | 816.5 / 816.1 | ours|up:sv_melee|up:sv_melee | 897.4 / 897.5 | +9.90% / +9.97% | - |
| hunter | melee-dps@weave | no all-ours arm | | | | | - |
| hunter | mm-lonewolf-raid | ours|ours|mm-lone-wolf-raid | 902.5 / 902.7 | ours|up:mm|marksmanship-ml-raid | 930.8 / 931.3 | +3.14% / +3.17% | - |
| hunter | mm-raid | ours|ours|marksmanship-ml-raid | 935.0 / 935.4 | turret|ours|marksmanship-ml-raid | 933.0 / 933.2 | -0.21% / -0.22% | Marksmanship: marksmanship-ml-raid |
| paladin | ret-dps | ours|ours|up:unsealed_wrath | 851.3 / 850.5 | default|ours|up:unsealed_wrath | 850.5 / 850.9 | -0.09% / +0.04% | Hybrid Protection/Retribution: prot-ret-ml-raid; Retribution: retribution-unsealed-wrath-raid |
| paladin | shockadin-raid | ours|ours|shockadin-holy-shock-raid | 855.9 / 855.2 | holy_shock|ours|shockadin-holy-shock-raid | 818.8 / 818.3 | -4.33% / -4.31% | Hybrid Holy/Retribution: shockadin-holy-shock-raid |
| hunter | survival-pet-raid | ours|ours|beast-survival-sv-melee-preset-raid | 912.3 / 912.2 | melee|ours|beast-survival-sv-melee-preset-raid | 912.3 / 912.2 | +0.00% / +0.00% | Hybrid Beast Mastery/Survival: beast-survival-sv-melee-preset-raid; Survival: survival-raptor-raid |
| warlock | affliction-raid | ours|ours|opt-affliction-raid-raid-dps | 837.9 / 837.9 | no upstream arm: the simulator ships no rotation or build file of this entry's tree (its warlock build files are filed Affliction, Demonology or Destruction, none Hybrid Affliction/Destruction), so only our rotation and our builds raced; this pick has never had an upstream arm |  |  | Hybrid Affliction/Destruction: opt-affliction-raid-raid-dps |
| warlock | demonology-raid | ours|ours|demonology-ml-raid | 956.9 / 956.4 | ours|up:demo_shadow_brand|demonology-ml-raid | 956.9 / 956.4 | +0.00% / +0.00% | Demonology: demonology-ml-raid |
| warlock | fire-destro-raid | ours|ours|shadow-bolt-hybrid-fire-open-raid | 835.1 / 835.4 | destro|up:destro|up:destro | 899.7 / 901.0 | +7.73% / +7.86% | - |
| warlock | incinerate-raid | ours|ours|destruction-incinerate-open-raid | 805.8 / 805.9 | destro|up:destro|up:destro | 899.7 / 901.0 | +11.65% / +11.81% | - |
| warlock | sb-raid | ours|ours|destruction-ml-raid | 833.8 / 834.1 | destro|up:destro|up:destro | 894.9 / 896.2 | +7.32% / +7.44% | - |
| druid | feral-bear-tank | ours|feral-combat-bear-preset-tank | 1.9231 / 1.9221 | upstream|feral-combat-bear-preset-tank | 1.9011 / 1.9009 | -1.14% / -1.10% | Feral Combat (tank): feral-combat-bear-preset-tank |
| paladin | prot-tank | ours|protection-ml-tank | 1.0129 / 1.0131 | upstream|protection-ml-tank | 0.9684 / 0.9693 | -4.39% / -4.32% | Protection (tank): prot-tank |
| warrior | prot-tank | ours|protection-ml-tank | 1.0137 / 1.0149 | upstream|sim preset: Protection | 0.9999 / 0.9998 | -1.36% / -1.49% | Protection (tank): protection-ml-tank |

## Breaks

- hunter melee-dps: ours|up:sv_melee|up:sv_melee 897.4 / 897.5 against ours|ours|melee-survival-raid 816.5 / 816.1 (+9.90% / +9.97%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|up:sv_melee 897.4 / 897.5 against ours|ours|melee-survival-raid 816.5 / 816.1 (+9.90% / +9.97%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|up:sv_melee|upstream rule 897.4 / 897.5 against ours|ours|melee-survival-raid 816.5 / 816.1 (+9.90% / +9.97%); no page pick in this entry
- hunter melee-dps: ours|up:sv_melee|beast-survival-open-raid 850.1 / 849.8 against ours|ours|melee-survival-raid 816.5 / 816.1 (+4.12% / +4.12%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|beast-survival-open-raid 850.1 / 849.8 against ours|ours|melee-survival-raid 816.5 / 816.1 (+4.12% / +4.12%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|beast-survival-open-raid|upstream rule 850.1 / 849.8 against ours|ours|melee-survival-raid 816.5 / 816.1 (+4.12% / +4.12%); no page pick in this entry
- hunter melee-dps: ours|up:sv_melee|melee-survival-raid 838.3 / 838.3 against ours|ours|melee-survival-raid 816.5 / 816.1 (+2.67% / +2.72%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|melee-survival-raid 838.3 / 838.3 against ours|ours|melee-survival-raid 816.5 / 816.1 (+2.67% / +2.72%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|melee-survival-raid|upstream rule 838.3 / 838.3 against ours|ours|melee-survival-raid 816.5 / 816.1 (+2.67% / +2.72%); no page pick in this entry
- hunter mm-lonewolf-raid: ours|up:mm|marksmanship-ml-raid 930.8 / 931.3 against ours|ours|mm-lone-wolf-raid 902.5 / 902.7 (+3.14% / +3.17%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|marksmanship-ml-raid 930.8 / 931.3 against ours|ours|mm-lone-wolf-raid 902.5 / 902.7 (+3.14% / +3.17%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|marksmanship-ml-raid|upstream rule 930.8 / 931.3 against ours|ours|mm-lone-wolf-raid 902.5 / 902.7 (+3.14% / +3.17%); no page pick in this entry
- hunter mm-lonewolf-raid: ours|up:mm|up:mm 912.4 / 912.3 against ours|ours|mm-lone-wolf-raid 902.5 / 902.7 (+1.10% / +1.06%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|up:mm 912.4 / 912.3 against ours|ours|mm-lone-wolf-raid 902.5 / 902.7 (+1.10% / +1.06%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|up:mm|upstream rule 912.4 / 912.3 against ours|ours|mm-lone-wolf-raid 902.5 / 902.7 (+1.10% / +1.06%); no page pick in this entry
- warlock fire-destro-raid: destro|up:destro|up:destro 899.7 / 901.0 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.1 / 835.4 (+7.73% / +7.86%); no page pick in this entry
- warlock fire-destro-raid: destro|up:destro|up:destro|upstream rule 899.7 / 901.0 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.1 / 835.4 (+7.73% / +7.86%); no page pick in this entry
- warlock fire-destro-raid: destro|ours|up:destro 843.7 / 843.5 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.1 / 835.4 (+1.03% / +0.98%); no page pick in this entry
- warlock fire-destro-raid: destro|ours|up:destro|upstream rule 843.7 / 843.5 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.1 / 835.4 (+1.03% / +0.98%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|up:destro 899.7 / 901.0 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+11.65% / +11.81%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|up:destro|upstream rule 899.7 / 901.0 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+11.65% / +11.81%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|destruction-incinerate-raid 862.3 / 862.9 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+7.02% / +7.08%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|destruction-incinerate-raid|upstream rule 862.3 / 862.9 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+7.02% / +7.08%); no page pick in this entry
- warlock incinerate-raid: ours|up:destro|up:destro 855.6 / 856.1 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+6.19% / +6.24%); no page pick in this entry
- warlock incinerate-raid: destro|ours|destruction-incinerate-raid 845.6 / 845.8 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+4.94% / +4.95%); no page pick in this entry
- warlock incinerate-raid: destro|ours|destruction-incinerate-raid|upstream rule 845.6 / 845.8 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+4.94% / +4.95%); no page pick in this entry
- warlock incinerate-raid: destro|ours|up:destro 843.7 / 843.5 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+4.71% / +4.68%); no page pick in this entry
- warlock incinerate-raid: destro|ours|up:destro|upstream rule 843.7 / 843.5 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+4.71% / +4.68%); no page pick in this entry
- warlock incinerate-raid: ours|up:destro|destruction-incinerate-raid 816.9 / 817.3 against ours|ours|destruction-incinerate-open-raid 805.8 / 805.9 (+1.38% / +1.41%); no page pick in this entry
- warlock sb-raid: destro|up:destro|up:destro 894.9 / 896.2 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+7.32% / +7.44%); no page pick in this entry
- warlock sb-raid: destro|up:destro|up:destro|upstream rule 894.9 / 896.2 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+7.32% / +7.44%); no page pick in this entry
- warlock sb-raid: destro|ours|up:destro 838.9 / 838.8 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+0.61% / +0.56%); no page pick in this entry
- warlock sb-raid: destro|ours|up:destro|upstream rule 838.9 / 838.8 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+0.61% / +0.56%); no page pick in this entry

Known, from the siml record: 2026-11-20 (search-improvements 0p): every upstream hunter rotation scores 360-500 DPS here on every build and option set, against 800-960 under ours: a conversion or setup gap, not a verdict; the hunter's talents were raced fairly (under our rotations), its rotations not. The paladin's rotations ran normally (the Holy Shock one without its Manual Crowd Pummeler swap).
