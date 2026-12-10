# Upstream parity at the refresh re-pin (2026-12-10, pin 14ebe8735)

What it compares: for each raid entry, our raid rotation against the official simulator's own rotations of that tree, each
crossed with our builds and the simulator's preset builds (and its option sets where it ships them), full raid, the entry's gear,
the same fights, 10,000 fights on seeds 1 and 2, on the pin 14ebe8735. An arm is rotation|build or rotation|options|build. A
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
| druid | feral-cat-dps | ours|feral-combat-open-raid | 957.5 / 957.3 | adaptive|feral-combat-open-raid | 957.5 / 957.3 | +0.00% / +0.00% | Feral Combat: feral-combat-open-raid |
| mage | arcane-dps | ours|arcane-fire-raid | 859.2 / 859.8 | arcaneFireFill|arcane-fire-raid | 859.2 / 859.8 | +0.00% / +0.00% | Arcane: arcane-fire-raid |
| mage | fire-raid | ours|fire-open-raid | 887.0 / 886.4 | deepFire|fire-open-raid | 879.9 / 880.6 | -0.80% / -0.65% | Fire: fire-open-raid |
| mage | frost-raid | ours|frost-ml-raid | 801.1 / 801.0 | frost|frost-ml-raid | 801.1 / 801.0 | +0.00% / -0.00% | Frost: frost-ml-raid |
| mage | frostfire-raid | ours|frostfire-ffb-raid | 804.0 / 803.2 | ffb|frostfire-ffb-raid | 804.0 / 803.2 | +0.00% / +0.00% | Hybrid Fire/Frost: frostfire-ffb-raid |
| hunter | bm-raid | ours|ours|beast-mastery-ml-raid | 900.8 / 900.6 | turret_hawk|ours|beast-mastery-ml-raid | 900.8 / 900.6 | +0.00% / +0.00% | Beast Mastery: beast-mastery-ml-raid; Hybrid Beast Mastery/Marksmanship: beast-marks-ml-raid |
| hunter | melee-dps | ours|ours|melee-survival-raid | 816.0 / 816.2 | ours|up:sv_melee|up:sv_melee | 898.1 / 897.3 | +10.07% / +9.94% | - |
| hunter | melee-dps@weave | no all-ours arm | | | | | - |
| hunter | mm-lonewolf-raid | ours|ours|mm-lone-wolf-raid | 902.4 / 902.7 | ours|up:mm|marksmanship-ml-raid | 930.8 / 931.3 | +3.14% / +3.17% | - |
| hunter | mm-raid | ours|ours|marksmanship-ml-raid | 935.0 / 935.2 | turret|ours|marksmanship-ml-raid | 933.0 / 933.2 | -0.21% / -0.22% | Marksmanship: marksmanship-ml-raid |
| paladin | ret-dps | ours|ours|up:unsealed_wrath | 850.3 / 850.1 | default|ours|up:unsealed_wrath | 850.8 / 851.0 | +0.07% / +0.10% | Hybrid Protection/Retribution: prot-ret-ml-raid; Retribution: retribution-unsealed-wrath-raid |
| paladin | shockadin-raid | ours|ours|shockadin-holy-shock-raid | 855.9 / 855.8 | holy_shock|ours|shockadin-holy-shock-raid | 818.2 / 819.0 | -4.39% / -4.29% | Hybrid Holy/Retribution: shockadin-holy-shock-raid |
| hunter | survival-pet-raid | ours|ours|beast-survival-sv-melee-preset-raid | 912.8 / 912.2 | melee|ours|beast-survival-sv-melee-preset-raid | 912.8 / 912.2 | +0.00% / +0.00% | Hybrid Beast Mastery/Survival: beast-survival-sv-melee-preset-raid; Survival: survival-raptor-raid |
| warlock | affliction-raid | ours|ours|opt-affliction-raid-raid-dps | 837.8 / 838.3 | no upstream arm: the simulator ships no rotation or build file of this entry's tree (its warlock build files are filed Affliction, Demonology or Destruction, none Hybrid Affliction/Destruction), so only our rotation and our builds raced; this pick has never had an upstream arm |  |  | Hybrid Affliction/Destruction: opt-affliction-raid-raid-dps |
| warlock | demonology-raid | ours|ours|demonology-ml-raid | 955.7 / 956.4 | ours|up:demo_shadow_brand|demonology-ml-raid | 955.7 / 956.4 | +0.00% / +0.00% | Demonology: demonology-ml-raid |
| warlock | fire-destro-raid | ours|ours|shadow-bolt-hybrid-fire-open-raid | 835.0 / 835.4 | destro|up:destro|up:destro | 899.9 / 900.6 | +7.77% / +7.81% | - |
| warlock | incinerate-raid | ours|ours|destruction-incinerate-open-raid | 805.4 / 806.2 | destro|up:destro|up:destro | 899.9 / 900.6 | +11.73% / +11.71% | - |
| warlock | sb-raid | ours|ours|destruction-ml-raid | 833.8 / 834.1 | destro|up:destro|up:destro | 895.1 / 895.8 | +7.35% / +7.40% | - |
| druid | feral-bear-tank | ours|feral-combat-bear-preset-tank | 1.9163 / 1.9159 | upstream|feral-combat-bear-preset-tank | 1.8918 / 1.8906 | -1.27% / -1.32% | Feral Combat (tank): feral-combat-bear-preset-tank |
| paladin | prot-tank | ours|protection-ml-tank | 1.0138 / 1.0136 | upstream|protection-ml-tank | 0.9694 / 0.9688 | -4.38% / -4.42% | Protection (tank): prot-tank |
| warrior | prot-tank | ours|protection-ml-tank | 1.0136 / 1.0134 | upstream|sim preset: Protection | 0.9991 / 0.9991 | -1.42% / -1.41% | Protection (tank): protection-ml-tank |

## Breaks

- hunter melee-dps: ours|up:sv_melee|up:sv_melee 898.1 / 897.3 against ours|ours|melee-survival-raid 816.0 / 816.2 (+10.07% / +9.94%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|up:sv_melee 898.1 / 897.3 against ours|ours|melee-survival-raid 816.0 / 816.2 (+10.07% / +9.94%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|up:sv_melee|upstream rule 898.1 / 897.3 against ours|ours|melee-survival-raid 816.0 / 816.2 (+10.07% / +9.94%); no page pick in this entry
- hunter melee-dps: ours|up:sv_melee|beast-survival-open-raid 850.2 / 850.1 against ours|ours|melee-survival-raid 816.0 / 816.2 (+4.19% / +4.15%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|beast-survival-open-raid 850.2 / 850.1 against ours|ours|melee-survival-raid 816.0 / 816.2 (+4.19% / +4.15%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|beast-survival-open-raid|upstream rule 850.2 / 850.1 against ours|ours|melee-survival-raid 816.0 / 816.2 (+4.19% / +4.15%); no page pick in this entry
- hunter melee-dps: ours|up:sv_melee|melee-survival-raid 837.8 / 838.4 against ours|ours|melee-survival-raid 816.0 / 816.2 (+2.68% / +2.71%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|melee-survival-raid 837.8 / 838.4 against ours|ours|melee-survival-raid 816.0 / 816.2 (+2.68% / +2.71%); no page pick in this entry
- hunter melee-dps: melee|up:sv_melee|melee-survival-raid|upstream rule 837.8 / 838.4 against ours|ours|melee-survival-raid 816.0 / 816.2 (+2.68% / +2.71%); no page pick in this entry
- hunter mm-lonewolf-raid: ours|up:mm|marksmanship-ml-raid 930.8 / 931.3 against ours|ours|mm-lone-wolf-raid 902.4 / 902.7 (+3.14% / +3.17%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|marksmanship-ml-raid 930.8 / 931.3 against ours|ours|mm-lone-wolf-raid 902.4 / 902.7 (+3.14% / +3.17%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|marksmanship-ml-raid|upstream rule 930.8 / 931.3 against ours|ours|mm-lone-wolf-raid 902.4 / 902.7 (+3.14% / +3.17%); no page pick in this entry
- hunter mm-lonewolf-raid: ours|up:mm|up:mm 912.4 / 912.2 against ours|ours|mm-lone-wolf-raid 902.4 / 902.7 (+1.11% / +1.06%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|up:mm 912.4 / 912.2 against ours|ours|mm-lone-wolf-raid 902.4 / 902.7 (+1.11% / +1.06%); no page pick in this entry
- hunter mm-lonewolf-raid: turret|up:mm|up:mm|upstream rule 912.4 / 912.2 against ours|ours|mm-lone-wolf-raid 902.4 / 902.7 (+1.11% / +1.06%); no page pick in this entry
- warlock fire-destro-raid: destro|up:destro|up:destro 899.9 / 900.6 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.0 / 835.4 (+7.77% / +7.81%); no page pick in this entry
- warlock fire-destro-raid: destro|up:destro|up:destro|upstream rule 899.9 / 900.6 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.0 / 835.4 (+7.77% / +7.81%); no page pick in this entry
- warlock fire-destro-raid: destro|ours|up:destro 843.3 / 844.8 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.0 / 835.4 (+0.99% / +1.13%); no page pick in this entry
- warlock fire-destro-raid: destro|ours|up:destro|upstream rule 843.3 / 844.8 against ours|ours|shadow-bolt-hybrid-fire-open-raid 835.0 / 835.4 (+0.99% / +1.13%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|up:destro 899.9 / 900.6 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+11.73% / +11.71%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|up:destro|upstream rule 899.9 / 900.6 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+11.73% / +11.71%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|destruction-incinerate-raid 862.9 / 862.7 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+7.14% / +7.01%); no page pick in this entry
- warlock incinerate-raid: destro|up:destro|destruction-incinerate-raid|upstream rule 862.9 / 862.7 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+7.14% / +7.01%); no page pick in this entry
- warlock incinerate-raid: ours|up:destro|up:destro 855.9 / 855.1 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+6.27% / +6.07%); no page pick in this entry
- warlock incinerate-raid: destro|ours|destruction-incinerate-raid 845.9 / 845.5 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+5.02% / +4.88%); no page pick in this entry
- warlock incinerate-raid: destro|ours|destruction-incinerate-raid|upstream rule 845.9 / 845.5 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+5.02% / +4.88%); no page pick in this entry
- warlock incinerate-raid: destro|ours|up:destro 843.3 / 844.8 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+4.71% / +4.79%); no page pick in this entry
- warlock incinerate-raid: destro|ours|up:destro|upstream rule 843.3 / 844.8 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+4.71% / +4.79%); no page pick in this entry
- warlock incinerate-raid: ours|up:destro|destruction-incinerate-raid 817.5 / 817.6 against ours|ours|destruction-incinerate-open-raid 805.4 / 806.2 (+1.51% / +1.42%); no page pick in this entry
- warlock sb-raid: destro|up:destro|up:destro 895.1 / 895.8 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+7.35% / +7.40%); no page pick in this entry
- warlock sb-raid: destro|up:destro|up:destro|upstream rule 895.1 / 895.8 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+7.35% / +7.40%); no page pick in this entry
- warlock sb-raid: destro|ours|up:destro 838.5 / 840.0 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+0.57% / +0.71%); no page pick in this entry
- warlock sb-raid: destro|ours|up:destro|upstream rule 838.5 / 840.0 against ours|ours|destruction-ml-raid 833.8 / 834.1 (+0.57% / +0.71%); no page pick in this entry

Known, from the siml record: 2026-11-20 (search-improvements 0p): every upstream hunter rotation scores 360-500 DPS here on every build and option set, against 800-960 under ours: a conversion or setup gap, not a verdict; the hunter's talents were raced fairly (under our rotations), its rotations not. The paladin's rotations ran normally (the Holy Shock one without its Manual Crowd Pummeler swap).
