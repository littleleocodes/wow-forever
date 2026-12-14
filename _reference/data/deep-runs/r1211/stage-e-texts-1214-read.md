# Page texts at 9774cb963: every line before and after (2026-12-14, for the Delegator's read)

Counts: {'dropped': 36, 'new': 18, 'changed': 36, 'unchanged': 9}. Consumables lines untouched (consumables_section rewrites them at render); leveling banners untouched.

## Footer (every raid page)

Client and date: sim_info.OFFICIAL_COMMITS['9774cb9'] (1.60.1.71346, the pin's spell data with the hotfixes as of 2026-12-11); page-tiers.json carries the pin only. The raids' date: the last read in raid-sources.json (2026-12-12). The setup sentences of the old footer are kept; its last sentence (lists chosen on 03b1a2c) goes: every list was made on 9774cb963.

Before:

> Raid numbers: the official wowsims/forever simulator at 9d41fb062 with game client data 1.60.1.71309 (2026-12-08); full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. Gear lists, and the item comparisons in them, were chosen on the earlier simulator version (03b1a2c, client 71037, 2026-11-24 to 12-01). The numbers shown for them here are measured on the current one (9d41fb0). The raids opened on 2026-12-09, after these lists; the lists are made again with their loot.

After:

> Numbers and gear lists come from the official wowsims/forever simulator at 9774cb963 (game client 1.60.1.71346, 2026-12-11), a model of the game. Raid numbers: full raid, 180 +- 15 s fights, 10,000 fights on two seeds; each build in its spec's True Pre-BiS list gear; a target of a creature type no worn item names (a Beast, unless the set holds a Beast-slaying item, so no item's bonus against a creature type counts; a hunter's Track Beasts and Improved Tracking do count on it); trainer ranks only; no world buffs; consumables as listed on each page. Spell Piercing (on items: "Decreases the magical resistances of your spell targets by N") counts as Forever's piercing bonus, the simulator's model of live combat logs: bonus damage past the target's resistance, none under about 5 points, none on most damage over time; raid bosses here have no resistance. True BiS includes the raids' drops seen on Wowhead Forever by 2026-12-12.

## Lines the hotfix table cannot decide (kept with "not confirmed in the simulator")

- mage|Arcane: "Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it."
- mage|Fire: "Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it."
- mage|Hybrid Arcane/Frost: "Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it."

Why: no Revelation spell (1248808, 1323377-1323419) changed in the pin's spell data between 9d41fb062 (to push 114836) and 9774cb963 (to push 114916), and no evidence note or commit names a 2026-12-08 change: the change may be server-side only, so the table cannot say either way.

## PvP waists with no standing in their record

None: every PvP waist line names its battleground and standing (gear-links.json's row standing).

## The hotfix table at 9774cb963

| Row | At the pin | Why |
|---|---|---|
| revelation-1125 | has | the pin models Revelation by EV-0149 (sim/common/forever/enchants.go), whose counts run to 2026-11-29 and hold the 2026-11-24/25 switches: one roll per hit event, a channel loses the charge to its first tick |
| revelation-1208 | undecided | no Revelation spell (1248808, 1323377-1323419) changed in the pin's spell data between 9d41fb062 (to push 114836) and 9774cb963 (to push 114916), and no evidence note or commit names a 2026-12-08 change: the change may be server-side only, so the table cannot say either way |
| enrage-114930 | lacks | push 114930 is after the pin's data (hotfixes to push 114916, sim_info 14ebe87) |
| pets-cut-114915 | has | the pin's data run to push 114916 (sim_info 14ebe87: pets' auto attack cut -20% -> -17%, demons included by upstream's ruling, EV-0280) |
| t1-5pc-1208 | has | the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said the simulator has it since 2026-12-10) |

## Every page line

Each: field, before, after ("(dropped)" or "(new)"), and the record or rule behind it. Lines marked NAMED are the ones the rules leave open for your read.

### druid|Balance

- **changed**  
  before: "Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Insect Swarm lasts 4 sec longer); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists."  
  after: (dropped)  
  dropped, t1-5pc-1208: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said the simulator has it since 2026-12-10))
- **lists_note**  
  before: "These lists were made before Balance's rework of 2026-11-25, for the earlier Balance build; this page's build is measured in them as shown."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on balance-dps: the page's pick (balance-moonkin-sim-raid) (page build balance-moonkin-sim-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "kept on a tie: the pushed set (druid-balance-prebis-alliance.gear.json)", maker_fp 5c270dda37ad, evaluated on balance-dps: balance-moonkin-sim-raid (page build balance-moonkin-sim-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots", maker_fp 5c270dda37ad, evaluated on balance-dps: balance-moonkin-sim-raid (page build balance-moonkin-sim-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, about 0.7% less."  
  text-races-1214.json: druid-balance-dungeon.gear.json, the shown set [732.976750245207, 732.7988243853223] against Valconian Sash [727.7792166804346, 727.5393748952728] (+0.71% less), Dustfeather Sash [728.0089092246026, 727.8982103421351] (+0.67% less), Oddly Magical Belt [727.0530195346355, 726.8133742558164] (+0.81% less)
### druid|Feral Combat (tank)

- **changed**  
  before: "Blizzard's hotfix push 114930 (in the client's hotfix cache on 2026-12-10, after the simulator's data) changed **Enrage**: it now gives part of its rage at once and the rest over its duration. No simulator has it yet; this build casts Enrage about 4 times a fight, so its numbers here lack the earlier rage."  
  after: "Blizzard's hotfix push 114930 (in the client's hotfix cache on 2026-12-10, after the simulator's data) changed **Enrage**: it now gives part of its rage at once and the rest over its duration. No simulator has it yet; this build casts Enrage about 2 times a fight, so its numbers here lack the earlier rage."  
  enrage-114930: the pin lacks it (push 114930 is after the pin's data (hotfixes to push 114916, sim_info 14ebe87)); casts from feral-bear-tank-page.json raid_casts (1.91)
- **dated**  
  before: "Grovekeeper Leggings: its stats changed in the simulator's data after this page's (15 expertise became 15 Agility): re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-14, chosen "before the lane+trinkets", maker_fp 5c270dda37ad, evaluated on feral-bear-tank: feral-combat-bear-preset-tank (page build feral-combat-bear-preset-tank), wowsims/forever 9774cb9639 (with this project's patches) | prebis: 2026-12-14, chosen "before the lane (as made)", maker_fp 5c270dda37ad, evaluated on feral-bear-tank: feral-combat-bear-preset-tank (page build feral-combat-bear-preset-tank), wowsims/forever 9774cb9639 (with this project's patches) | bis: 2026-12-13, chosen "all-slots, weights at the pick", maker_fp 5c270dda37ad, evaluated on feral-bear-tank: feral-combat-bear-preset-tank (page build feral-combat-bear-preset-tank), wowsims/forever 9774cb9639 (with this project's patches)
- **tank**  
  before: "Tank value 1.99: this build's threat and damage taken against the hand-written bear build (7/35/9) (= 1.00) in the same True Pre-BiS gear; this build: threat 2555 a second, damage taken 428 a second. A class's tank value compares builds of that class only. The reference is a weak bear build, so the 1.99 says this build is about twice as good as it, not as other classes' tanks."  
  after: "Tank value 2.00: this build's threat and damage taken against the hand-written bear build (7/35/9) (= 1.00) in the same True Pre-BiS gear; this build: threat 2583 a second, damage taken 442 a second. A class's tank value compares builds of that class only. The reference is a weak bear build, so the 2.00 says this build is about twice as good as it, not as other classes' tanks."  
  page-tiers.json druid|Feral Combat (tank) prebis (pin 9774cb963): value 1.99695, threat and damage taken the mean of seeds 1 and 2
- **tank_bis (new, under True BiS)**  
  before: (new)  
  after: "This set holds about 12% more threat than the earlier one (2,788 against 2,484 a second) and takes a little more damage (430 against 414 a second)."  
  page-tiers.json True BiS now (9774cb963) against origin/main's page-tiers True BiS (the pushed set, measured on 9d41fb062), means of two seeds; the warrior's last sentence of the design ("keep the higher-threat pieces: the 2nd best in each slot says what it gives up") dropped with "2nd best", since without it the sentence names no pieces
### hunter|Beast Mastery

- **changed**  
  before: "Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot, Multi-Shot and Strider Kick cooldowns 1 sec shorter); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists."  
  after: (dropped)  
  dropped, t1-5pc-1208: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said the simulator has it since 2026-12-10))
- **bags.prebis**  
  before: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-beast-mastery.json gear.prebis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Eaglehorn Long Bow; no price (the user's rule); Alliance source only
- **bags.bis**  
  before: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-beast-mastery.json gear.bis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Eaglehorn Long Bow; no price (the user's rule); Alliance source only
- **bags.dungeon**  
  before: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-beast-mastery.json gear.dungeon.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Riphook; no price (the user's rule); Alliance source only
### hunter|Hybrid Beast Mastery/Marksmanship

- **changed**  
  before: "Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot, Multi-Shot and Strider Kick cooldowns 1 sec shorter); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists."  
  after: (dropped)  
  dropped, t1-5pc-1208: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said the simulator has it since 2026-12-10))
- **bags.prebis**  
  before: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-hybrid-beast-mastery-marksmanship.json gear.prebis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Eaglehorn Long Bow; no price (the user's rule); Alliance source only
- **bags.bis**  
  before: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-hybrid-beast-mastery-marksmanship.json gear.bis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Eaglehorn Long Bow; no price (the user's rule); Alliance source only
- **bags.dungeon**  
  before: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-hybrid-beast-mastery-marksmanship.json gear.dungeon.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Riphook; no price (the user's rule); Alliance source only
### hunter|Hybrid Beast Mastery/Survival

- **changed**  
  before: "Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot, Multi-Shot and Strider Kick cooldowns 1 sec shorter); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists."  
  after: (dropped)  
  dropped, t1-5pc-1208: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said the simulator has it since 2026-12-10))
- **bags.prebis**  
  before: "Quiver or ammo pouch: Gnoll Skin Bandolier, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Shells (made by engineers; the auction house, about 29 copper each)."  
  after: "Quiver or ammo pouch: Gnoll Skin Bandolier, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Shells (made by engineers; the auction house)."  
  raidsim/ml/hunter-hybrid-beast-mastery-survival.json gear.prebis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Precisely Calibrated Boomstick; no price (the user's rule); Alliance source only
- **bags.bis**  
  before: "Quiver or ammo pouch: Gnoll Skin Bandolier, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Shells (made by engineers; the auction house, about 29 copper each)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-hybrid-beast-mastery-survival.json gear.bis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Crystalstring Hornbow; no price (the user's rule); Alliance source only
- **bags.dungeon**  
  before: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-hybrid-beast-mastery-survival.json gear.dungeon.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Satyr's Bow; no price (the user's rule); Alliance source only
### hunter|Marksmanship

- **changed**  
  before: "Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot, Multi-Shot and Strider Kick cooldowns 1 sec shorter); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists."  
  after: (dropped)  
  dropped, t1-5pc-1208: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said the simulator has it since 2026-12-10))
- **lists_note**  
  before: "These lists were made for the Lone Wolf build, the pick until 2026-12-08; this build is measured in them as shown. A re-make for this build is pending; what it would gain is not measured (the Beast Mastery lists' set, made for a build with a pet, does 0.5% less for this build)."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-11, chosen "before the lane (as made)", maker_fp 5c270dda37ad, evaluated on mm-raid: the page's pick (marksmanship-ml-raid) (page build marksmanship-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on mm-raid: marksmanship-ml-raid (page build marksmanship-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-12, chosen "previous, repaired", maker_fp 5c270dda37ad, evaluated on mm-raid: marksmanship-ml-raid (page build marksmanship-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **bags.prebis**  
  before: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-marksmanship.json gear.prebis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Eaglehorn Long Bow; no price (the user's rule); Alliance source only
- **bags.bis**  
  before: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-marksmanship.json gear.bis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Eaglehorn Long Bow; no price (the user's rule); Alliance source only
- **bags.dungeon**  
  before: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-marksmanship.json gear.dungeon.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Satyr's Bow; no price (the user's rule); Alliance source only
- **banner**  
  before: "This page's build changed on 2026-12-08: the Lone Wolf build, the pick before, now does 974 against this build's 1004 (2026-12-10, client 1.60.1.71346). Blizzard's class tuning of 2026-12-04 lowered Lone Wolf (20% to 15%), Arcane Shot (30% less), Hunter's Mark (143 to 90) and Trueshot Aura (100 to 90), and the build with a pet lost less. The Lone Wolf build is under Other setups, just below."  
  after: "This page's build changed on 2026-12-08: the Lone Wolf build, the pick before, now does 973 against this build's 1004 (2026-12-14, client 1.60.1.71346). Blizzard's class tuning of 2026-12-04 lowered Lone Wolf (20% to 15%), Arcane Shot (30% less), Hunter's Mark (143 to 90) and Trueshot Aura (100 to 90), and the build with a pet lost less. The Lone Wolf build is under Other setups, just below."  
  mm-lonewolf-raid-page.json (2026-12-14) mm-lone-wolf-raid 972.89; page-tiers Marksmanship prebis 1003.91
### hunter|Survival

- **changed**  
  before: "Blizzard's hotfixes since 2026-12-08 changed the Tier 1 5-piece bonus (Aimed Shot, Multi-Shot and Strider Kick cooldowns 1 sec shorter); the simulator has the change since its update of 2026-12-10. Tier 1 drops in the raids that opened on 2026-12-09, after this page's lists."  
  after: (dropped)  
  dropped, t1-5pc-1208: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: Tier 1 set bonuses; the line itself said the simulator has it since 2026-12-10))
- **bags.prebis**  
  before: "Quiver or ammo pouch: Gnoll Skin Bandolier, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Shells (made by engineers; the auction house, about 29 copper each)."  
  after: "Quiver or ammo pouch: Gnoll Skin Bandolier, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Shells (made by engineers; the auction house)."  
  raidsim/ml/hunter-survival.json gear.prebis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Precisely Calibrated Boomstick; no price (the user's rule); Alliance source only
- **bags.bis**  
  before: "Quiver or ammo pouch: Gnoll Skin Bandolier, 15% ranged attack speed (Stormpike Guard (Alliance) or Frostwolf Clan (Horde), Revered: the Alterac Valley quartermasters). Ammo: Thorium Shells (made by engineers; the auction house, about 29 copper each)."  
  after: "Quiver or ammo pouch: Harpy Hide Quiver, 15% ranged attack speed (Stormpike Guard, Revered: the Alterac Valley quartermaster). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-survival.json gear.bis.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Crystalstring Hornbow; no price (the user's rule); Alliance source only
- **bags.dungeon**  
  before: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house, about 47 copper each; in Classic an engineer's Thorium Shells are traded for them in Ironforge and Orgrimmar: not checked in Forever)."  
  after: "Quiver or ammo pouch: Ribbly's Quiver, 14% ranged attack speed (Ribbly Screwspigot, Blackrock Depths (about 20% a run)). Ammo: Thorium Headed Arrow (the auction house; in Classic an engineer's Thorium Shells are traded for them in Ironforge: not checked in Forever)."  
  raidsim/ml/hunter-survival.json gear.dungeon.bag (hunter_bags_1130.py run 2026-12-14: no record changed); ranged Satyr's Bow; no price (the user's rule); Alliance source only
### mage|Arcane

- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **dated**  
  before: (new)  
  after: "Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it."  
  revelation-1208 undecided (no Revelation spell (1248808, 1323377-1323419) changed in the pin's spell data between 9d41fb062 (to push 114836) and 9774cb963 (to push 114916), and no evidence note or commit names a 2026-12-08 change: the change may be server-side only, so the table cannot say either way); a list of the page holds Revelation: ['prebis', 'bis']
- **waist**  
  before: "Waist: Dustfeather Sash, or Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), the same within 0.2%."  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, the same within 0.2%."  
  text-races-1214.json: mage-arcane-dungeon.gear.json, the shown set [787.4836352493858, 786.9263083502492] against Dustfeather Sash [787.011336083013, 786.2627612735001] (+0.07% less), Clutch of Andros [786.7305544832955, 785.4699307763457] (+0.14% less), Thuzadin Sash [783.164932816413, 782.1698146686698] (+0.58% less)
- **pierce** unchanged: "Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear."  
  arcane-fire-raid takes Arcane Subtlety: True
### mage|Fire

- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **dated**  
  before: (new)  
  after: "Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it."  
  revelation-1208 undecided (no Revelation spell (1248808, 1323377-1323419) changed in the pin's spell data between 9d41fb062 (to push 114836) and 9774cb963 (to push 114916), and no evidence note or commit names a 2026-12-08 change: the change may be server-side only, so the table cannot say either way); a list of the page holds Revelation: ['prebis']
- **waist**  
  before: "Waist: Highlander's Cloth Girdle (PvP), or Dustfeather Sash without PvP, about 0.4% less."  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, about 0.4% less."  
  text-races-1214.json: mage-fire-dungeon.gear.json, the shown set [810.374257761174, 811.4512690629455] against Dustfeather Sash [806.9888578425241, 807.8010538164654] (+0.43% less), Clutch of Andros [805.7392385952147, 807.0945459562959] (+0.55% less), Thuzadin Sash [804.465714770177, 805.1174915984473] (+0.76% less)
- **pierce** unchanged: "Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear."  
  fire-open-raid takes Arcane Subtlety: True
### mage|Frost

- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **waist**  
  before: "Waist: Highlander's Cloth Girdle (PvP), or Dustfeather Sash without PvP, about 0.5% less."  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, about 0.5% less."  
  text-races-1214.json: mage-frost-dungeon.gear.json, the shown set [749.4487910866773, 748.7685861806414] against Dustfeather Sash [745.9425661256431, 745.3798104904167] (+0.46% less), Valconian Sash [744.805798421774, 744.126980308918] (+0.62% less), Clutch of Andros [744.7424364451207, 744.6513897699489] (+0.59% less)
- **costs.prebis**  
  before: "Elemental Mage Staff (about 327 gold on one realm's Alliance auction house, November 2026) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 1.0% less."  
  after: "Elemental Mage Staff (the auction house) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 1.0% less."  
  text-races-1214.json costs|mage|Frost|prebis|944: shown [853.5697379781708, 853.6537472235893], earlier [845.0912875080239, 845.7597254101157]
- **costs.bis**  
  before: "Elemental Mage Staff (about 327 gold on one realm's Alliance auction house, November 2026) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 0.8% less."  
  after: "Elemental Mage Staff (the auction house) with Spellblasting, or Sageblade + Tome of the Ice Lord, about 1.1% less."  
  text-races-1214.json costs|mage|Frost|bis|944: shown [884.4598737978488, 885.9327175503969], earlier [875.4049736821337, 875.862064605194]
- **pierce** unchanged: "Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear."  
  frost-ml-raid takes Arcane Subtlety: True
### mage|Hybrid Arcane/Frost

- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **dated**  
  before: (new)  
  after: "Revelation changed in Blizzard's hotfixes of 2026-12-08; that change is not confirmed in the simulator, so the numbers here may not show it."  
  revelation-1208 undecided (no Revelation spell (1248808, 1323377-1323419) changed in the pin's spell data between 9d41fb062 (to push 114836) and 9774cb963 (to push 114916), and no evidence note or commit names a 2026-12-08 change: the change may be server-side only, so the table cannot say either way); a list of the page holds Revelation: ['prebis', 'bis']
- **pierce** unchanged: "Spell Piercing: this build's Arcane Subtlety already gives 15, past the bonus's floor of about 5 without any gear."  
  arcane-frost-open-raid takes Arcane Subtlety: True
### mage|Hybrid Fire/Frost

- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **waist**  
  before: "Waist: Highlander's Cloth Girdle (PvP), or Clutch of Andros without PvP, about 0.1% less."  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Clutch of Andros without PvP, about 0.6% less."  
  text-races-1214.json: mage-hybrid-fire-frost-dungeon.gear.json, the shown set [740.4626583484468, 740.0307929230969] against Clutch of Andros [736.1279555616117, 736.2078348056563] (+0.55% less), Sash of the Burning Heart [734.7825041099071, 735.8287385212395] (+0.67% less), Thuzadin Sash [734.5212374446015, 734.9640365320779] (+0.74% less)
### paladin|Hybrid Holy/Retribution

- **waist**  
  before: "Waist: Barrage Girdle, or Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), the same within 0.2%."  
  after: (dropped)  
  dropped: the page's Easy waist is no PvP reward now (or no race)
### paladin|Hybrid Protection/Retribution

- **waist**  
  before: "Waist (Horde): Defiler's Lamellar Girdle (PvP: Arathi Basin, Honored), or Omokk's Girth Restrainer without PvP, about 0.6% less."  
  after: "Waist: Highlander's Lamellar Girdle (PvP: Arathi Basin, Honored), or Omokk's Girth Restrainer without PvP, about 0.6% less."  
  text-races-1214.json: paladin-hybrid-protection-retribution-dungeon.gear.json, the shown set [706.5813848288551, 706.7002846821579] against Omokk's Girth Restrainer [702.3353296993272, 702.5102118357476] (+0.60% less), Warpwood Binding [701.80157661858, 702.2412978930739] (+0.65% less), Cliff Walker's Cinch [700.1846539147723, 700.3587445242691] (+0.90% less)
- **costs.prebis**  
  before: "Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.7% less."  
  after: "Destiny (the auction house) with Crusader, or The Blackrock Slicer, about 1.5% less."  
  text-races-1214.json costs|paladin|Hybrid Protection/Retribution|prebis|647: shown [800.784754315921, 800.8674931084292], earlier [788.9125026987989, 789.1608658609107]
- **costs.bis**  
  before: "Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.7% less."  
  after: (dropped)  
  dropped: Destiny is not in paladin-hybrid-protection-retribution-bis.gear.json now
### paladin|Protection (tank)

- **dated** unchanged: "The Immovable Object: its block value changed in the simulator's data after this page's (79 to 66): re-chosen at the next update."  
  KEPT by the rule (NAMED): not every set was made for the page's build on the pin. The item is in the page's lists: ['prebis']. Stamps: dungeon: 2026-12-14, chosen "kept on a tie: the base (paladin-protection-dungeon.gear.json)", maker_fp 5c270dda37ad, evaluated on prot-tank: protection-ml-tank (page build prot-tank), wowsims/forever 9774cb9639 (with this project's patches) | prebis: 2026-12-14, chosen "before the lane (as made)", maker_fp 5c270dda37ad, evaluated on prot-tank: protection-ml-tank (page build prot-tank), wowsims/forever 9774cb9639 (with this project's patches) | bis: 2026-12-14, chosen "all-slots", maker_fp 5c270dda37ad, evaluated on prot-tank: protection-ml-tank (page build prot-tank), wowsims/forever 9774cb9639 (with this project's patches)
- **tank**  
  before: "Tank value 1.00: this build is the class's reference, in its True Pre-BiS gear (threat 1461 a second, damage taken 184 a second). A class's tank value compares builds of that class only."  
  after: "Tank value 1.00: this build is the class's reference, in its True Pre-BiS gear (threat 1459 a second, damage taken 181 a second). A class's tank value compares builds of that class only."  
  page-tiers.json paladin|Protection (tank) prebis (pin 9774cb963): value 1.00042, threat and damage taken the mean of seeds 1 and 2
- **preset**  
  before: "The simulator's own Default build: 1 (+0.40% against this page's 1), level within the 0.5% the pages use."  
  after: "The simulator's own Default build: 1.00 (+0.38% against this page's 1.00), level within the 0.5% the pages use."  
  prot-tank-page.json sim preset: Default 1.00424 against page-tiers prebis 1.00042
### paladin|Retribution

- **preset**  
  before: "The simulator's own Unsealed Wrath build: 941 (+0.39% against this page's 937), level within the 0.5% the pages use."  
  after: "The simulator's own Unsealed Wrath build: 947 (+0.38% against this page's 943), level within the 0.5% the pages use."  
  ret-dps-page.json sim preset: Unsealed Wrath 946.9 against page-tiers prebis 943.29
- **costs.prebis**  
  before: "Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.4% less."  
  after: "Destiny (the auction house) with Crusader, or The Blackrock Slicer, about 1.7% less."  
  text-races-1214.json costs|paladin|Retribution|prebis|647: shown [942.938347165528, 943.6462803035533], earlier [927.1110765924083, 927.2320087519265]
- **costs.bis**  
  before: "Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or The Blackrock Slicer, about 0.4% less."  
  after: (dropped)  
  dropped: Destiny is not in paladin-retribution-bis.gear.json now
### priest|Hybrid Discipline/Holy

- **waist**  
  before: (new)  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Thuzadin Sash without PvP, about 0.2% less."  
  text-races-1214.json: priest-hybrid-discipline-holy-dungeon.gear.json, the shown set [591.1701660259605, 591.6356029068784] against Thuzadin Sash [589.9286369985531, 589.9756358835826] (+0.24% less), Satyrmane Sash [589.2158731132417, 589.3550685217174] (+0.36% less), Valconian Sash [588.846600984055, 589.0804410588198] (+0.41% less)
### priest|Shadow

- **lists_note**  
  before: "These lists were made for Shadow (optimized) (17/3/31), a build close to this page's Shadow — Raid (16/0/35): their stat values are within about 1% of each other, so the lists stand."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "kept on a tie: the pushed set (priest-shadow-dungeon-alliance.gear.json)", maker_fp 5c270dda37ad, evaluated on shadow-dps: the page's pick (shadow-ml-raid) (page build shadow-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "kept on a tie: the pushed set (priest-shadow-prebis-alliance.gear.json)", maker_fp 5c270dda37ad, evaluated on shadow-dps: shadow-ml-raid (page build shadow-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots, weights at the pick", maker_fp 5c270dda37ad, evaluated on shadow-dps: shadow-ml-raid (page build shadow-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **note** unchanged: "With about 50 haste rating or more (none of the lists below has any), the rotation without Mind Flay clipping is as good or better: +0.4% at 50, +0.5% at 100."  
  kept as is (NAMED): a rotation note, measured before this pin; no rule covers it
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Satyrmane Sash without PvP, about 0.8% less."  
  text-races-1214.json: priest-shadow-dungeon.gear.json, the shown set [824.4968310136379, 825.1529562870468] against Dustfeather Sash [816.5795008081186, 817.1723651039355] (+0.96% less), Valconian Sash [818.0466570935909, 818.6008769656468] (+0.79% less), Satyrmane Sash [818.2224175088153, 818.7825628384144] (+0.77% less)
### rogue|Assassination

- **dated**  
  before: "Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on assassination-raid: the page's pick (assassination-open-raid) (page build assassination-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on assassination-raid: assassination-open-raid (page build assassination-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots, weights at the pick", maker_fp 5c270dda37ad, evaluated on assassination-raid: assassination-open-raid (page build assassination-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Mugger's Belt without PvP, about 0.4% less."  
  text-races-1214.json: rogue-assassination-dungeon.gear.json, the shown set [939.0948371128168, 939.5903001614898] against Mugger's Belt [936.1900939282925, 935.7021831518989] (+0.36% less), Cloudrunner Girdle [933.2439811832436, 933.8586965516538] (+0.62% less), Frostbite Girdle [930.8688239136374, 931.4288504123457] (+0.87% less)
### rogue|Combat

- **dated**  
  before: "Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on combat-swords-raid: the page's pick (combat-venom-preset-raid) (page build combat-venom-preset-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on combat-swords-raid: combat-venom-preset-raid (page build combat-venom-preset-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots", maker_fp 5c270dda37ad, evaluated on combat-swords-raid: combat-venom-preset-raid (page build combat-venom-preset-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **variant**  
  before: "With daggers: Combat — daggers (21/30/0, Backstab from behind) in its own dagger lists, 983 (-5.3% against Combat — Venom, swords, 1037)."  
  after: "With daggers: Combat — daggers (21/30/0, Backstab from behind; dagger main hand, mace off hand) in its own dagger lists, 990 (-4.6% against Combat — Venom, swords, 1037)."  
  combat-daggers-raid-page.json (2026-12-14) combat-ml-raid 989.51; page-tiers Combat prebis 1037.29
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Cloudrunner Girdle without PvP, about 0.6% less."  
  text-races-1214.json: rogue-combat-dungeon.gear.json, the shown set [936.9614041156552, 937.7611515428646] against Cloudrunner Girdle [931.3638427309187, 932.1781658527166] (+0.60% less), Frostbite Girdle [928.3348238687973, 929.1526050492095] (+0.92% less), Vosh'gajin's Strand [925.8096317435824, 926.5974428087242] (+1.19% less)
### rogue|Hybrid Assassination/Combat

- **dated**  
  before: "Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on combat-daggers-raid: the page's pick (daggers-split-open-raid) (page build daggers-split-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "kept on a tie: the pushed set (rogue-hybrid-assassination-combat-prebis.gear.json)", maker_fp 5c270dda37ad, evaluated on combat-daggers-raid: daggers-split-open-raid (page build daggers-split-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots, weights at the pick", maker_fp 5c270dda37ad, evaluated on combat-daggers-raid: daggers-split-open-raid (page build daggers-split-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Mugger's Belt without PvP, about 0.4% less."  
  text-races-1214.json: rogue-hybrid-assassination-combat-dungeon.gear.json, the shown set [897.9205191761337, 898.5679038198995] against Mugger's Belt [894.6045262906568, 895.1834418115371] (+0.37% less), Cloudrunner Girdle [892.4653445474416, 893.2171585551513] (+0.60% less), Frostbite Girdle [889.8699890861178, 890.6769827405901] (+0.89% less)
### rogue|Hybrid Assassination/Subtlety

- **lists_note**  
  before: "These lists were made for this build's earlier version (Vile Poisons in place of Improved Gouge, changed on 2026-12-08); this build is measured in them as shown."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on subtlety-raid: the page's pick (hybrid-assassination-subtlety-open-raid) (page build hybrid-assassination-subtlety-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on subtlety-raid: hybrid-assassination-subtlety-open-raid (page build hybrid-assassination-subtlety-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots", maker_fp 5c270dda37ad, evaluated on subtlety-raid: hybrid-assassination-subtlety-open-raid (page build hybrid-assassination-subtlety-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **preset** unchanged: "The simulator's own Hemo Seal Fate build: 1063 (+0.17% against this page's 1061), level within the 0.5% the pages use."  
  combat-swords-raid-page.json sim preset: Hemo Seal Fate 1062.69 against page-tiers prebis 1060.93
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Cloudrunner Girdle without PvP, about 0.6% less."  
  text-races-1214.json: rogue-hybrid-assassination-subtlety-dungeon.gear.json, the shown set [971.8119341406914, 970.7068889798368] against Cloudrunner Girdle [965.3884874004503, 964.7476033273481] (+0.64% less), Frostbite Girdle [962.2970927199794, 961.5981365964597] (+0.96% less), Clutch of Andros [959.8066961173868, 959.840361223424] (+1.18% less)
### rogue|Subtlety

- **dated**  
  before: "Felstriker: its proc rate changed in the simulator's data after this page's: was 0.55 procs a minute, now 0.5 procs a minute; its buff now goes up within the swing that procs it; re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on subtlety-raid: the page's pick (subtlety-ml-raid) (page build subtlety-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "kept on a tie: the pushed set (rogue-subtlety-prebis.gear.json)", maker_fp 5c270dda37ad, evaluated on subtlety-raid: subtlety-ml-raid (page build subtlety-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots", maker_fp 5c270dda37ad, evaluated on subtlety-raid: subtlety-ml-raid (page build subtlety-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **dated**  
  before: "Honor-rank weapons: the swords the "If you have the honor rank" lines name were measured on 2026-11-27, before client 1.60.1.71309, on which **Hemorrhage** deals 210% weapon damage with a dagger and 145% with any other weapon; the gain is not measured again, and with this page's dagger (Felstriker) it may not hold. Measured again with the next list re-make."  
  after: (dropped)  
  dropped: the honor-rank swords were measured again on the pin by stage B's make (gear-links rank_variant: prebis 2026-12-12 +1.98% (12,000 fights, seeds 1 and 2; main hand Felstriker); bis 2026-12-13 +1.06% (12,000 fights, seeds 1 and 2; main hand Rumination)); no re-race needed. Stamps: prebis: 2026-12-12, chosen "kept on a tie: the pushed set (rogue-subtlety-prebis.gear.json)", maker_fp 5c270dda37ad, evaluated on subtlety-raid: subtlety-ml-raid (page build subtlety-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "all-slots", maker_fp 5c270dda37ad, evaluated on subtlety-raid: subtlety-ml-raid (page build subtlety-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Leather Girdle (PvP: Arathi Basin, Honored), or Cloudrunner Girdle without PvP, about 0.6% less."  
  text-races-1214.json: rogue-subtlety-dungeon.gear.json, the shown set [1024.214639748415, 1024.9964865126321] against Cloudrunner Girdle [1017.9665806547556, 1018.7876391316674] (+0.61% less), Frostbite Girdle [1014.574828834744, 1015.3778208034755] (+0.94% less), Vosh'gajin's Strand [1011.6653257444143, 1012.4332770509741] (+1.23% less)
### shaman|Elemental

- **dated**  
  before: "Hand of Edward the Odd: its proc rate changed in the simulator's data after this page's: was 1 proc a minute, now 1.15 procs a minute; re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-11, chosen "previous, repaired", maker_fp 5c270dda37ad, evaluated on elemental-dps: the page's pick (opt-elemental-dps-raid-dps) (page build opt-elemental-dps-raid-dps), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "kept on a tie: the pushed set (shaman-elemental-prebis-alliance.gear.json)", maker_fp 5c270dda37ad, evaluated on elemental-dps: opt-elemental-dps-raid-dps (page build opt-elemental-dps-raid-dps), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "keep-sets-and-effects", maker_fp 5c270dda37ad, evaluated on elemental-dps: opt-elemental-dps-raid-dps (page build opt-elemental-dps-raid-dps), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **preset**  
  before: "The simulator's own Standard build: 865 (+0.01% against this page's 865), level within the 0.5% the pages use."  
  after: (dropped)  
  dropped: the pick is ahead now (elemental-dps-page.json sim preset: Standard 865.6 against page-tiers prebis 866.06, -0.05%)
- **waist**  
  before: "Waist: Barrage Girdle, or Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), the same within 0.2%."  
  after: (dropped)  
  dropped: the page's Easy waist is no PvP reward now (or no race)
### shaman|Enhancement

- **dated**  
  before: "Spiritcaller Leggings: its stats changed in the simulator's data after this page's (no expertise now, 11 spell power and 11 healing instead; Strength 16 to 18, Agility 14 to 12, Intellect 15 to 14): re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on enhancement-dps: the page's pick (enhancement-open-raid) (page build enhancement-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "before the lane (as made)", maker_fp 5c270dda37ad, evaluated on enhancement-dps: enhancement-open-raid (page build enhancement-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "the prebis set (as made)", maker_fp 5c270dda37ad, evaluated on enhancement-dps: enhancement-open-raid (page build enhancement-open-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
### shaman|Hybrid Elemental/Enhancement

- **dated**  
  before: "Spiritcaller Leggings: its stats changed in the simulator's data after this page's (no expertise now, 11 spell power and 11 healing instead; Strength 16 to 18, Agility 14 to 12, Intellect 15 to 14): re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on enhancement-dps: the page's pick (elemental-enhancement-ml-raid) (page build elemental-enhancement-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | prebis: 2026-12-12, chosen "previous", maker_fp 5c270dda37ad, evaluated on enhancement-dps: elemental-enhancement-ml-raid (page build elemental-enhancement-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md) | bis: 2026-12-13, chosen "the prebis set (as made)", maker_fp 5c270dda37ad, evaluated on enhancement-dps: elemental-enhancement-ml-raid (page build elemental-enhancement-ml-raid), wowsims/forever 9774cb963 (stage A/B, stage-a-stop-1212.md)
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Lizardhide Girdle (PvP: Arathi Basin, Honored), or Clutch of Andros without PvP, the same within 0.2%."  
  text-races-1214.json: shaman-hybrid-elemental-enhancement-dungeon.gear.json, the shown set [897.3639102165721, 897.5300601096347] against Warpwood Binding [896.1273792186952, 896.194231699751] (+0.14% less), Clutch of Andros [896.4176133562178, 896.746352685131] (+0.10% less), Ketharas' Linked Belt [895.1699316026039, 895.715951923335] (+0.22% less)
### warlock|Affliction

- **waist**  
  before: (new)  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Valconian Sash without PvP, about 0.7% less."  
  text-races-1214.json: warlock-affliction-dungeon.gear.json, the shown set [849.8710798759225, 850.4393628221446] against Valconian Sash [843.4663448698535, 844.4764933643561] (+0.73% less), Oddly Magical Belt [842.6405239089285, 843.6496492586726] (+0.83% less), Satyrmane Sash [843.6265708941334, 844.2973488509748] (+0.73% less)
### warlock|Demonology

- **changed**  
  before: "Blizzard's hotfixes cut pets' auto attack damage (20% on 2026-12-08, 17% since 2026-12-09). Demons take the cut in the game (the official simulator's count of combat logs, 2026-12-10: a Sayaad's median hit 0.80 of before), and this page's numbers include it since 2026-12-10: this build reads 1.1% lower than without it."  
  after: (dropped)  
  dropped, pets-cut-114915: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: pets' auto attack cut -20% -> -17%, demons included by upstream's ruling, EV-0280))
- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **waist**  
  before: "Waist: Highlander's Cloth Girdle (PvP), or Clutch of Andros without PvP, about 0.6% less."  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Clutch of Andros without PvP, about 0.7% less."  
  text-races-1214.json: warlock-demonology-dungeon.gear.json, the shown set [863.423302460866, 863.3814118987566] against Clutch of Andros [856.985820955453, 857.426134446647] (+0.72% less), Valconian Sash [856.0185236573166, 855.8050455180576] (+0.87% less), Dustfeather Sash [856.9607599953212, 856.8266807691525] (+0.75% less)
### warlock|Destruction

- **changed**  
  before: "Blizzard's hotfixes cut pets' auto attack damage (20% on 2026-12-08, 17% since 2026-12-09). Demons take the cut in the game (the official simulator's count of combat logs, 2026-12-10: a Sayaad's median hit 0.80 of before), and this page's numbers include it since 2026-12-10: this build reads 1.0% lower than without it."  
  after: (dropped)  
  dropped, pets-cut-114915: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: pets' auto attack cut -20% -> -17%, demons included by upstream's ruling, EV-0280))
- **waist**  
  before: "Waist: Highlander's Cloth Girdle (PvP), or Satyrmane Sash without PvP, about 0.7% less."  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Dustfeather Sash without PvP, about 0.6% less."  
  text-races-1214.json: warlock-destruction-dungeon.gear.json, the shown set [827.0263783765674, 827.5889895373047] against Dustfeather Sash [821.5537680013502, 822.3847600206219] (+0.65% less), Valconian Sash [820.6761117193889, 821.2516042498387] (+0.77% less), Satyrmane Sash [821.0148027482581, 821.3400115539233] (+0.74% less)
### warlock|Hybrid Affliction/Destruction

- **changed**  
  before: "Blizzard's hotfixes cut pets' auto attack damage (20% on 2026-12-08, 17% since 2026-12-09). Demons take the cut in the game (the official simulator's count of combat logs, 2026-12-10: a Sayaad's median hit 0.80 of before), and this page's numbers include it since 2026-12-10: this build reads 1.1% lower than without it."  
  after: (dropped)  
  dropped, pets-cut-114915: the pin has it (the pin's data run to push 114916 (sim_info 14ebe87: pets' auto attack cut -20% -> -17%, demons included by upstream's ruling, EV-0280))
- **dated**  
  before: "Revelation was changed in the game on 2026-11-25 (it no longer lasts through a whole channelled spell, and rolls once per area spell, not once per target): its number here is from before that change; re-chosen at the next update. It changed again in Blizzard's hotfixes of 2026-12-08, which no simulator has yet."  
  after: (dropped)  
  dropped: the 2026-11-25 part, revelation-1125 (the pin has it); the 2026-12-08 part goes to the Revelation line below where a list holds Revelation
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Cloth Girdle (PvP: Arathi Basin, Honored), or Satyrmane Sash without PvP, about 1.0% less."  
  text-races-1214.json: warlock-hybrid-affliction-destruction-dungeon.gear.json, the shown set [745.0660091197254, 745.7685128164495] against Satyrmane Sash [738.0817479969635, 738.5793390457864] (+0.95% less), Valconian Sash [737.7045404051054, 738.3265815227555] (+0.99% less), Deeproar Cord [737.925017095606, 738.2512788125647] (+0.98% less)
### warrior|Arms

- **preset** unchanged: "The simulator's own Arms build: 952 (+0.32% against this page's 949), level within the 0.5% the pages use."  
  arms-battle-raid-page.json sim preset: Arms 951.7 against page-tiers prebis 948.67
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Plate Girdle (PvP: Arathi Basin, Honored), or Omokk's Girth Restrainer without PvP, the same within 0.2%."  
  text-races-1214.json: warrior-arms-dungeon.gear.json, the shown set [799.3582733177453, 799.6735813552824] against Omokk's Girth Restrainer [797.797142692608, 798.11235709841] (+0.19% less), Warpwood Binding [795.9809993594214, 796.2443269743519] (+0.43% less), Cloudrunner Girdle [795.2663391636676, 795.7682071214728] (+0.50% less)
- **costs.prebis**  
  before: "Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or Arcanite Champion, about 3.3% less."  
  after: "Destiny (the auction house) with Crusader, or Arcanite Champion, about 3.2% less."  
  text-races-1214.json costs|warrior|Arms|prebis|647: shown [948.5959517984434, 948.7348096662141], earlier [918.1192526920605, 918.412037377501]
- **costs.bis**  
  before: "Destiny (about 285 gold on one realm's Alliance auction house, November 2026) with Crusader, or Blackblade of Shahram, about 3.5% less. Blackblade of Shahram's haste reaches only the wielder since 2026-11-25; you keep it either way, so this gap does not move."  
  after: "Destiny (the auction house) with Crusader, or Blackblade of Shahram, about 2.9% less. Blackblade of Shahram's haste reaches only the wielder since 2026-11-25; you keep it either way, so this gap does not move."  
  text-races-1214.json costs|warrior|Arms|bis|647: shown [955.8962809640749, 955.1942370890866], earlier [928.3908846795312, 927.8827028283998]
### warrior|Fury

- **variant** unchanged: "With a two-handed weapon: Fury — two-hander (20/31/0) in its own two-hander lists, 970 (-2.3% against dual-wield's 993)."  
  arms-2h-raid-page.json (2026-12-14) fury-open-raid 970.11; page-tiers Fury prebis 992.69
- **waist**  
  before: (new)  
  after: "Waist: Highlander's Plate Girdle (PvP: Arathi Basin, Honored), or Omokk's Girth Restrainer without PvP, about 0.3% less."  
  text-races-1214.json: warrior-fury-dungeon.gear.json, the shown set [823.3925225723848, 823.2459253228485] against Omokk's Girth Restrainer [821.064060110904, 820.9182178645775] (+0.28% less), Marksman's Girdle [819.5629024832439, 818.9583064408935] (+0.49% less), Cloudrunner Girdle [817.9822390976043, 817.6035624614707] (+0.67% less)
### warrior|Protection (tank)

- **dated**  
  before: "The Immovable Object: its block value changed in the simulator's data after this page's (79 to 66): re-chosen at the next update."  
  after: (dropped)  
  dropped: every set made on 9774cb963 for the page's build. Stamps: dungeon: 2026-12-14, chosen "all-slots, weights at the pick", maker_fp 5c270dda37ad, evaluated on prot-tank: protection-ml-tank (page build protection-ml-tank), wowsims/forever 9774cb9639 (with this project's patches) | prebis: 2026-12-14, chosen "all-slots", maker_fp 5c270dda37ad, evaluated on prot-tank: protection-ml-tank (page build protection-ml-tank), wowsims/forever 9774cb9639 (with this project's patches) | bis: 2026-12-13, chosen "all-slots, weights at the pick", maker_fp 5c270dda37ad, evaluated on prot-tank: protection-ml-tank (page build protection-ml-tank), wowsims/forever 9774cb9639 (with this project's patches)
- **tank**  
  before: "Tank value 1.02: this build's threat and damage taken against the hand-written Protection build (12/5/34) (= 1.00) in the same True Pre-BiS gear; this build: threat 1790 a second, damage taken 245 a second. A class's tank value compares builds of that class only."  
  after: "Tank value 1.02: this build's threat and damage taken against the hand-written Protection build (12/5/34) (= 1.00) in the same True Pre-BiS gear; this build: threat 1766 a second, damage taken 239 a second. A class's tank value compares builds of that class only."  
  page-tiers.json warrior|Protection (tank) prebis (pin 9774cb963): value 1.0237, threat and damage taken the mean of seeds 1 and 2
- **tank_bis (new, under True BiS)**  
  before: (new)  
  after: "This set takes about a fifth less damage than the earlier one (189 against 240 a second) and holds about a tenth less threat (1,596 against 1,801)."  
  page-tiers.json True BiS now (9774cb963) against origin/main's page-tiers True BiS (the pushed set, measured on 9d41fb062), means of two seeds; the warrior's last sentence of the design ("keep the higher-threat pieces: the 2nd best in each slot says what it gives up") dropped with "2nd best", since without it the sentence names no pieces

