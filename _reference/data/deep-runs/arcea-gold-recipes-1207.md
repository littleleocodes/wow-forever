# Arcea: the enchants and tailoring patterns worth buying or grinding for gold (draft, 2026-12-07)

**Re-priced 2026-12-09** after Blizzard's profession hotfix of 2026-12-08 (119 of these recipes take fewer reagents) and on that day's
market: `arcea-gold-recipes-1209.md`. This file stays as written on 2026-12-07.

A draft for the Delegator. It changes nothing: no page, plan or To-do change until the user has seen it.

**Data and what each tag means**
- **[AH]**: the user's ForeverTape auction data, measured.
  - AHCopy scan of 2026-12-07 13:04: cheapest listing and units listed now.
  - Insights export of 2026-12-06 16:25: the usual sale price and sales a day. Insights' daily counts run high (Mooncloth reads 448 a
    day), so treat them as an upper bound and plan on about a tenth of them.
- **[client]**: the 1.60.1.71309 tables: recipe items' prices, binding and reputation gates; skill ranges in SkillLineAbility.
- **[Classic]**: the cmangos Classic tables (sources, disenchant bands, trainer lists).
- **[web: site]**: a named site. Wowhead Forever's drop counts include Classic's, so they are leads, not Forever measurements.
- **[model]**: our own arithmetic.
- **[unknown]**: not found.

**Arcea now** (armory 2026-12-07 10:27):
- Professions: Tailoring 232/300, Enchanting 225/300.
- Gold: about 120g, the README of 2026-12-07.
- Mooncloth (known): one every 95 hours; two in the bank.

**Arithmetic**
- Margin = the usual sale price × 0.95 (the 5% cut), minus the materials at the cheapest of the auction house now, a vendor the add-on
  has seen, or bolts made from cloth [model].
- The deposit at risk is small for everything here (under 1g at 12 hours) [model].
- "Yellow N" is the client's orange-to-yellow line. A recipe is learnable and craftable about 20 points below it: the 310-320 recipes
  need 300 [client + Classic].

**Files**
- Scripts: `deep-runs/arcea_gold_recipes_1207.py` (writes `arcea-gold-recipes-1207.json`) and `deep-runs/arcea_prof_route_1207.py`.
- Route output: `deep-runs/arcea-prof-route-1207.txt`.

## The answer, in four groups

### 1. Buy now

| What | Cost | Why |
|---|---|---|
| Felcloth ×2 for every Mooncloth cooldown | 1.74g [AH] | Each Mooncloth sells for 57g after the cut. It sells at 58.93g now, 103 are listed, and Insights reads 448 sold a day. **The best gold he has**: about 14g a day for one click every four days [AH, model]. |
| Pattern: Mooncloth Circlet | 10.0g, 3 listed [AH] | +40g a craft (6 Mooncloth). Each Mooncloth is worth 65.6g inside it against 57.1g sold as cloth. Needs Tailoring ~300 (yellow 295) [client]. |
| Pattern: Mooncloth Shoulders | 8.1g, 9 listed [AH] | +17g a craft (5 Mooncloth), 62.3g per Mooncloth. One listed at 389g, usually 313g [AH]. Needs ~290. |
| Formula: Enchant Boots - Greater Agility | 0.96g, 46 listed [AH] | 19 of our 41 specs' True Pre-BiS lists use this enchant (the demand proxy below). Materials 32.5g (8 Greater Eternal Essence). Needs ~300. |
| Formula: Enchant Gloves - Greater Agility | 4.56g, 31 listed [AH] | 12 specs' lists. Materials 3.0g. Needs ~270, so it is **on his way up as well** (yellow 290). |
| Formula: Enchant Bracer - Superior Stamina; Weapon - Fiery Weapon | 0.75g and 0.42g [AH] | Tanks' and a few melee lists (2 specs each). Pennies to hold. |
| Formula: Enchant Cloak - Superior Defense | 2g vendor [Classic vendor; client price] | His last skill-up recipe (291-300), and a tank cloak. |

### 2. Grind a reputation for

| Faction (his standing) | What it unlocks | Why |
|---|---|---|
| **Azeroth Commerce Authority** (Neutral 2000/3000) | Formula: Enchant Necklace - Healing Power, Spell Power and Agility (120 Merchant's Favor each at Alynsia, Redridge, or Beneris, the Barrens [web: Wowhead Forever]; Friendly [web: conquestcapped]); Cloak - Agility (240 Favor [web: Wowhead Forever]; 22 specs' lists); Bracer - Greater Spellpower and Off-Hand - Wisdom (Honored, 240 Favor) [web] | The necklace enchants are **the most-used enchants in our lists**: Healing Power 27 of 41 specs, Spell Power 14, Agility 14. He can make them **at his skill today** (yellow 225; materials 16.7-26.1g). Bracer - Greater Spellpower (18 specs) and Off-Hand - Wisdom (17) are the most-used 300 enchants after those. He holds 6 writs, 4 sealed writs and 5 crates [bags, 12-06]. |
| **Timbermaw Hold** (Neutral 490) | Pattern: Mantle of the Timbermaw (Revered, 4g vendor); Wisdom of the Timbermaw (Honored, 2.2g); Formula: Weapon - Agility (Honored) and 2H - Agility (Friendly) [Classic; recipe-rep.json] | The Mantle earns +37.8g a craft (5 Mooncloth, 66.5g per Mooncloth), and 6 are listed at 400g [AH]. It is also his own best shoulders (12-06 research). The weapon formulas cover 10 and 9 specs' lists. Reachable to Exalted (Classic's rule, unconfirmed for Forever) [rep-attainable.json]. |
| **Barkskin Burrow** (new) | Pattern: Mooncloth Reagent Bag: Dala Fairmaw, Mount Hyjal, for 10 Deadwood Tribal Beads [web: Wowhead Forever]; Honored [web: conquestcapped] | +5.1g a bag (1 Mooncloth, 64g per Mooncloth); 16 listed, 17 sold a day [AH]. Small. Worth taking on the way to the Honored satchel, not by itself. Its standings are disputed [rep-attainable.json]. |
| Thorium Brotherhood (Neutral 700) | Formula: Weapon - Strength (Friendly), Mighty Spirit (Honored) [Classic] | 10 and 7 specs' lists; materials 47g and 62g. A service only. Revered at most (an assumption) [rep-attainable.json]. |

### 3. Farm or snipe

| Pattern or formula | Source | Earns |
|---|---|---|
| Pattern: Belt of the Archmage | 172g now, 5 listed, usually 193g [AH]. Knot Thimblejack's Cache, Dire Maul North: 4 of 282 caches (1.4%) [web: Wowhead Forever] | **+114.5g a craft**, the best margin in Tailoring; 16 sold a day [AH]. Each belt takes 8 Mooncloth (73.3g per Mooncloth against 57.1g as cloth). Needs 300. Payback: 2 belts. |
| Pattern: Gloves of Spell Mastery | 41.1g now, 3 listed [AH]. Blackrock Spire and Blackrock Depths trash, about 1 in 2,400-9,600 kills; Eternium Lockbox 2 of 2,600 [web: Wowhead Forever] | **+104.1g a craft** (8 Mooncloth, 71.9g per Mooncloth); 11 sold a day [AH]. Needs 300. Payback: 1 craft. **Buy rather than farm.** |
| Pattern: Cloak of Warding | none listed [AH]. Knot Thimblejack's Cache, 34 of 282 (12%) [web: Wowhead Forever] | +11.7g a cloak, no Mooncloth; 6 listed, 8 sold a day [AH]. Needs ~300. A free extra on every DM North tribute run with the key. |
| Pattern: Inferno Gloves | none listed [AH]. Knot Thimblejack's Cache, 27 of 282 (9.6%) [web: Wowhead Forever] | +11.4g, no Mooncloth, but **26 are listed** against 18 sold a day [AH]: crowded. |
| Pattern: Robe of Winter Night | none listed [AH]. Cobalt Mageweaver, Winterspring, 20 of 937 kills (2.1%) [web: Wowhead Forever] | +5.4g; 52 sold a day [AH]. |
| Pattern: Runed Stygian Leggings / Boots | 90.9g / 42.5g [AH] | +5.8g / +5.4g a craft: patterns too dear for the margin. Snipe only under ~15g. |
| Formula: Enchant Weapon - Crusader | **reachable on the AH**: 3 listed from 451g, usually 304g; 13 sold a day [AH]. Scarlet Spellbinder, Western Plaguelands, 18 of 5,916 kills (0.3%) [web: Wowhead Forever] | 15 specs' True Pre-BiS lists. Materials 25.0g. A trade-window service only (no scrolls, below). **Only if the user wants to sell Crusader as a service**: tips are unknown, so no payback can be given. |
| Formula: Enchant Chest - Greater Stats | 351g, 7 listed [AH] | 20 specs' True lists; materials 53.9g. Same reasoning as Crusader. |
| Formula: Enchant Chest - Major Intellect | 99.7g, 6 listed [AH]; Scarlet Enchanter, Eastern Plaguelands, 4 of 295 kills (1.4%) [web: Wowhead Forever] | 7 specs' lists; his own chest enchant. |

### 4. Skip

| What | Why |
|---|---|
| Pattern: Mooncloth Bag | Each Mooncloth is worth 55.8g inside it, under the 57.1g it sells for as cloth [AH, model]. |
| Pattern: Runed Stygian Belt; Big Bag of Enchantment; Argent Boots | They sell for less than their materials (-6.2g, -1.5g, -3.4g) [AH]. |
| Brilliant Wizard Oil, Brilliant Mana Oil | Zandalar Tribe: Zul'Gurub is not in Forever [rep-attainable.json]. |
| Molten Core formulas (Weapon - Spell Power, Healing Power; Flarecore) | Molten Core is not in Forever. Hydraxian Waterlords cannot be raised [rep-attainable.json]. |
| 2H - Spellblasting, Gloves - Arcane / Holy Power, 2H - Mighty Spell Power | Each needs a material that is not on the market (Blood of Heroes, Skin of Shadow, Stratholme Holy Water) or a phase-2 material [AH, client]. Re-check after 2026-12-09. |
| Wands, oils and the Arcane Forge as products | +0.4-2.1g each [AH]. Below: no more than pocket change. |
| Disenchanting for profit | Only 4 green lots are listed below their disenchant value (about 0.1g each). Only one craft disenchants for more than its materials (Dreambough Wand, +0.39g) [AH, Classic tables]. |
| Runecloth patterns for gold | Every Runecloth craft sells for less than its materials (Runecloth Shoulders -2.0g, 798 sold a day) [AH]. They are skill-up recipes. |

## 1. Tailoring: patterns from 225 to 300, against today's market

The full table of 471 recipes is in `arcea-gold-recipes-1207.json` [AH]. These are the patterns with a margin, and those people ask
about:

| Pattern | Yellow | Materials | Sells (after the cut) | Margin | Sold a day | Listed | Binds | Mooncloth | Value per Mooncloth |
|---|---|---|---|---|---|---|---|---|---|
| Mooncloth (known) | 270 | 1.74g | 57.1g | **+55.4g** | 448* | 103 | no | makes one | (57.1g as cloth) |
| Belt of the Archmage | 310 | 578.8g | 693.3g | **+114.5g** | 16* | 5 | no | 8 | 73.3g |
| Gloves of Spell Mastery | 310 | 504.7g | 608.9g | **+104.1g** | 11* | 4 | no | 8 | 71.9g |
| Mooncloth Circlet | 295 | 360.0g | 400.0g | +40.0g | 7.9* | 1 | no | 6 | 65.6g |
| Mantle of the Timbermaw | 305 | 330.0g | 367.9g | +37.8g | 9.4* | 6 | no | 5 | 66.5g |
| Mooncloth Shoulders | 290 | 296.3g | 313.4g | +17.1g | 6* | 1 | no | 5 | 62.3g |
| Cloak of Warding | 295 | 54.1g | 65.8g | +11.7g | 7.9* | 6 | no | 0 | |
| Inferno Gloves | 295 | 19.7g | 31.1g | +11.4g | 18* | 26 | no | 0 | |
| Runed Stygian Leggings | 300 | 27.1g | 32.9g | +5.8g | 7* | 1 | no | 0 | |
| Robe of Winter Night | 260 | 40.6g | 46.0g | +5.4g | 52* | 6 | no | 0 | |
| Runed Stygian Boots | 300 | 23.6g | 29.0g | +5.4g | 5* | 2 | no | 0 | |
| Mooncloth Reagent Bag | 270 | 65.5g | 70.6g | +5.1g | 17* | 16 | no | 1 | 64.0g |
| Wisdom of the Timbermaw | 270 | 24.0g | 28.9g | +4.9g | 37* | 17 | no | 0 | |
| Felcloth Bag | 260 | 29.0g | 32.4g | +3.3g | 44* | 9 | no | 0 | |
| Mooncloth Bag | 270 | 71.8g | 68.7g | -3.1g | 40* | 35 | no | 1 | 55.8g: **not a gold recipe** |

\* Insights' counts, which run high.

Skill needed: he has 232. Every row but Mooncloth, Robe of Winter Night and Felcloth Bag needs ~290-300.

**The Mooncloth test** (the brief's rule) [model]:
- A Mooncloth pattern is a gold recipe only when it earns more per Mooncloth than the cloth sells for: 57.1g after the cut.
- Per Mooncloth: the belt 73.3g, the gloves 71.9g, the Mantle 66.5g, the circlet 65.6g, the reagent bag 64.0g, the shoulders 62.3g.
  The Mooncloth Bag fails at 55.8g.
- His cooldown makes about 7.6 Mooncloth a month, almost one belt [client cooldown 95 h; model].
- Buying Mooncloth at 58.93g works too: the margins above are figured that way. One belt ties up about 580g, five times his gold.
- So the order is:
  1. sell Mooncloth while gold is short;
  2. at 300, put his own Mooncloth into gloves or a belt;
  3. buy Mooncloth for them once his gold allows.

**Forever-new Tailoring at 300** [client: recipe items]:
- Manaflare, Conviction and Demonheart patterns: price 0 in the client, bind on pickup; source unknown.
- Fel Cape, Cloak of Earth and Sky, Robes of Fiery Devastation, Mana-infused Cord, Rime-encrusted Boots, Felblood Soul Bag: patterns
  at 50g, bind on pickup.
- Scarlet Augur's set: price 0, binds on equip.
- None of these has a sale history yet [AH].

## 2. Enchanting

### (a) Products he can list

| Product | Yellow | Materials | Sells | Margin | Sold a day | Listed |
|---|---|---|---|---|---|---|
| Arcane Forge (camp object, Forever) | 300 | 24.6g | 26.8g | +2.1g | 18* | 19 |
| Lesser Eternal Wand | 265 | 1.9g | 3.0g | +1.1g | 31* | 12 |
| Greater Eternal Wand | 285 | 8.7g | 9.4g | +0.7g | 7* | 4 |
| Dreambough Wand | 235 | 1.7g | 2.3g | +0.6g | 53* | 14 |
| Enchanted Leather / Thorium | 250 | 1.5g / 0.7g | | +0.15g / +0.05g | 4,634* / 668* | 593 / 360 |

[AH]. No product earns more than pocket change. Brilliant oils cannot be learnt (Zandalar).

### (b) Enchants as a trade-window service

How enchants are sold: Forever has no enchant scrolls or vellum in play [web: timesaver, a Blizzard forum thread; 12-06 research].
**Not checked in game.** Check: at 300, does the enchanting window offer "make scroll"?

**Demand proxy** [model]: how many of our 41 specs' Easy and True Pre-BiS lists use each enchant (the tier gear sets). This is a
proxy, not sales. Material turnover beside it [AH]:
- Greater Eternal Essence 2,822 a day*;
- Large Brilliant Shard 2,005*;
- Illusion Dust 8,602*.
Enchanters are buying.

| Enchant | Specs' lists | Yellow | Materials | Formula: how and cost |
|---|---|---|---|---|
| Necklace - Healing Power (Forever) | 27 | 225 | 16.7g | 120 Merchant's Favor at Alynsia (Redridge) or Beneris (the Barrens) [web: Wowhead Forever]; ACA Friendly [web: conquestcapped]; binds on pickup [client] |
| Chest - Lesser Intellect | 24 (Easy lists only) | 115 | 0.04g | 6.0g on the AH; vendor in Classic [AH; Classic]: a low enchant, little to charge |
| Cloak - Agility (Forever) | 22 | 320 | 15.0g | 240 Merchant's Favor, the same ACA vendors [web: Wowhead Forever]; binds on pickup [client] |
| Chest - Greater Stats | 20 | 320 | 53.9g | 351g, 7 listed [AH] |
| Boots - Greater Agility | 19 | 315 | 32.5g | **0.96g, 46 listed** [AH] |
| Bracer - Greater Spellpower (Forever) | 18 | 320 | 18.0g | 240 Merchant's Favor, the same vendors [web: Wowhead Forever]; ACA Honored [web: conquestcapped] |
| Off-Hand - Wisdom (Forever) | 17 | 320 | 29.2g | ACA Honored, 240 Favor [web] |
| Weapon - Crusader | 15 | 320 | 25.0g | 451g now, usually 304g [AH] |
| Necklace - Spell Power / Agility (Forever) | 14 / 14 | 225 | 26.1g / 22.6g | 120 Merchant's Favor each, the same vendors [web: Wowhead Forever] |
| Gloves - Greater Agility | 12 | 290 | 3.0g | **4.56g, 31 listed** [AH]; Legashi Rogue, Azshara, 58 of 7,474 (0.8%) [web: Wowhead Forever] |
| Bracer - Agility (Forever) | 12 | 320 | 150.7g (2 Nexus Crystals) | Mage Hunter, Desolace, 43 of 2,046 (2.1%) [web: Wowhead Forever]: materials too dear for a service |
| Weapon - Agility / Strength | 10 / 10 | 310 | 48.5g / 47.3g | Timbermaw Honored / Thorium Friendly [Classic] |
| 2H - Agility | 9 | 310 | 68.0g | Timbermaw Friendly [Classic] |
| Gloves - Agility | 8 | 200 | 0.07g | **known** [armory] |
| Chest - Major Intellect | 7 | 310 | 12.8g | 99.7g [AH]; Scarlet Enchanter 1.4% [web: Wowhead Forever] |
| Shield - Spirit | 5 | 200 | 0.14g | **known** |

Several common list enchants have no formula: Armor kits, Libram-style head and leg enchants, Scope (+7). These are other professions'
or quest items.

### (c) Disenchanting
- Auction lots below their disenchant value: 4 (Guardian Gloves, Golden Scale Bracers, Crimson Silk Vest, Green Leather Bracers) at
  0.16-0.20g against about 0.27g [AH; Classic disenchant bands]. Tens of silver; not a plan.
- Tailoring as disenchant fodder: no pattern he knows or can learn makes an item worth more disenchanted than its materials, except the
  Dreambough Wand (Enchanting, +0.39g) [AH; Classic disenchant bands].
- Disenchant what he gets for free: dungeon greens and blues at 51+ give Large Brilliant Shards (2.94g) and Greater Eternal Essence
  (3.95g), and a blue has a 0.5% Nexus Crystal (61.7g) [AH; Classic].

## 3. How to get each short-list recipe, and the payback

Payback = how many crafts at today's margin repay the recipe. Days assume a careful share of a tenth of Insights' daily sales [model].

| Recipe | Get it | Cost | Payback |
|---|---|---|---|
| Mooncloth (known) | | | |
| Pattern: Mooncloth Circlet | AH (3 listed); rare drops: Blackrock Spire trash, Winterspring yetis, Stratholme skeletons, ~1 in 4,000-20,000 [web: Wowhead Forever] | 10.0g | 1 craft (+40g), under 2 days |
| Pattern: Mooncloth Shoulders | AH (9 listed); rare drops: Blackrock Depths, Hinterlands and Zul'Farrak trash, ~1 in 2,000-24,000 [web: Wowhead Forever] | 8.1g | 1 craft (+17g) |
| Pattern: Gloves of Spell Mastery | AH (3 listed); Eternium Lockbox 2 of 2,600 [web: Wowhead Forever] | 41.1g | 1 craft (+104g), about 1 day |
| Pattern: Belt of the Archmage | AH (5 listed); Knot's Cache 1.4% [web] | 172.0g | 2 crafts (+114.5g each), 1-2 days, but 16 Mooncloth |
| Pattern: Mantle of the Timbermaw | Timbermaw Hold quartermaster, Revered [Classic; client] | 4g + Neutral → Revered | 1 craft (+37.8g) once Revered |
| Pattern: Cloak of Warding | Knot's Cache 12% [web] | DM North runs | 1 craft (+11.7g) |
| Formula: Boots / Gloves - Greater Agility | AH | 0.96g / 4.56g | service fees, unknown |
| ACA necklace formulas | Alynsia (Redridge) or Beneris (the Barrens), 120 Merchant's Favor each [web: Wowhead Forever] | writs (he holds 15) | service fees, unknown |

## 4. Ranked answer

See "The answer, in four groups" at the top.

## 5. After 2026-12-09 (guesses marked)

- **Mooncloth demand.** The Artisan's Tier (Tailoring's mage, warlock and priest sets) takes Mooncloth: 9 for a tailor's four pieces
  [web: kami-labs 2026-11-21], or 6-8 [web: conquestcapped]. Its patterns come from Guardians of Hyjal (legs at Friendly).
  - *Guess*: Mooncloth's price rises in the first weeks. Keep the two in the bank until then (as his To-do says).
  - The patterns' standing is not reachable before the raids [rep-attainable.json].
- **Resistance gear.** Molten Core is not in Forever. Onyxia needs fire resistance only in the Classic sense.
  - *Guess*: fire-resistance cloaks and Cenarion formulas sell somewhat.
  - Cenarion Circle's repeatable texts are off [web: Blizzard hotfix excerpt 2026-11-25].
- **New patterns and formulas.**
  - The raids' Malleable Essence of Nature unlocks Robes of Fiery Devastation, Mana-infused Cord, Rime-encrusted Boots and Torch of
    Light [client: reagents].
  - 2H - Mighty Spell Power's Fel Crystal and Torbernite are phase-2 materials [web, 12-06].
  - *Guess*: the first weeks' sellers earn the most.
- **December tuning.** The re-pin of stage C changes simulator numbers, not prices. A spec's enchant choice can move in our lists (the
  demand proxy), not in the game.

## 6. Cost of both professions to 300, at today's prices, in the cheapest order

**Enchanting 225 → 300: about 36g net plus 7g for formulas** [AH, model; `arcea_prof_route_1207.py`]

| Skill | Recipe | Crafts | Cost |
|---|---|---|---|
| 225-233 | Enchanted Leather (trainer) | 8 | sells back, +0.8g |
| 233-241 | Enchanted Thorium (trainer) | 8 | +0.4g |
| 241-244 | Boots - Stamina (formula 0.2g, AH) | 4 | 0.6g |
| 244-252 | Lesser Mana Oil (vendor formula 1g) | 8 | 1.6g |
| 252-256 | Chest - Superior Stamina (known) | 6 | 1.2g |
| 256-267 | Lesser Mana Oil | 12 | 4.1g |
| 267-275 | Wizard Oil (vendor formula 2g) | 8 | 4.0g |
| 275-284 | Bracer - Greater Stamina (formula 0.4g, AH) | 14 | 7.3g |
| 284-288 | Wizard Oil | 4 | 4.1g |
| 288-291 | Boots - Greater Stamina (he holds 3 formulas) | 3 | 3.5g |
| 291-300 | Cloak - Superior Defense (vendor formula 2g) | 9 | 10.9g |

- With only what he knows, he stops at 285 for 72g, the planner's route.
- **Check in game**: the trainer teaches Enchanted Leather and Thorium (Classic's trainer list; Forever's own list is not in our data),
  and the formula vendors stock Lesser Mana Oil, Wizard Oil and Cloak - Superior Defense.

**Tailoring 232 → 300: about 229g net plus 45g for patterns** [AH, model]

| Skill | Recipe | Crafts | Cost |
|---|---|---|---|
| 232-234 | Shadoweave Shoulders (trainer) | 8 | sells back, +3.8g |
| 234-236 | Shadoweave Mask (8.4g, AH) | 6 | +2.1g |
| 236-238 | Shadoweave Boots (trainer) | 7 | +1.5g |
| 238-240 | Dreamweave Circlet (known) | 5 | +1.3g |
| 240-247 | Cindercloth Cloak (12.9g, AH) | 7 | +2.9g |
| 247-256 | Cindercloth Pants (2.0g, AH), Soul Pouch (vendor) | 14 | +3.9g |
| 256-264 | Ghostweave Vest (9.8g) and Pants (4.1g), AH | 9 | 3.1g |
| 264-270 | Wizardweave Leggings (3.0g), Felcloth Boots (0.5g), AH | 13 | 7.0g |
| 270-283 | Runecloth Headband (1.0g), Runecloth Shoulders (1.1g), Brightcloth Pants (0.6g), AH | 19 | 34.8g |
| 283-300 | Runecloth Shoulders | 42 | 199.3g |

- The route sells at most 8 of each craft, and no more than a day's sales [model, the planner's rule].
- Each step picks the cheapest skill point, so the route buys 11 cheap patterns (45g). Patterns over 15g are left out:
  - with every listed pattern allowed: 74g net plus 288g of patterns (Runed Stygian, Wizardweave Turban);
  - known recipes only: he stops at 260 for 341g;
  - trainer and vendor recipes only: he stops at 280 for 420g.
- **The Mooncloth fix**:
  - no Mooncloth recipe is in the skill path: Mooncloth's 95-hour cooldown is excluded since 2026-12-06, and its patterns use 59g
    cloth;
  - with them allowed, the search pays for 200 Mooncloth (11,786g) and "makes" 1,782g by selling 8 belts and 8 gloves, which is a
    gold plan needing 300, not a skill path.
- Materials for the whole path: Bolt of Runecloth ×655 (164g), Ironweb Spider Silk ×121 (119g), Rune Thread ×104, Bolt of Mageweave
  ×136, Ghost Dye ×37, Rugged Leather ×255 [AH].
- **Check in game**:
  - the 255-300 trainer patterns (Classic's Artisan list) and their fees;
  - whether Runecloth Shoulders' 42 crafts can be cut with a Forever-new recipe (Earthenweave, Ghostweave Hood/Mantle: sources
    Ghostweave Hood: Withered Protector, Felwood, 1.4%; Earthenweave Crown: Searing Ghoul, Western Plaguelands, 1.6% [web: Wowhead
    Forever]; neither is listed, and both sell for less than their materials [AH]).

**Both: about 315g at today's prices, against his 120g** [model]:
- Enchanting first: 43g, and it pays at once through the ACA necklaces at 225.
- Then Tailoring as gold allows: the Mooncloth sales (57g each) fund it.
- At 300: the gloves or the belt with his own Mooncloth.

## In-game checks only he can make (one line each)

1. Enchanting window at 300, or now: is there a "make scroll" button? (Decides whether enchants can be sold on the AH at all.)
2. ACA quartermaster: are the Necklace formulas sold at Friendly, and for how much Merchant's Favor?
3. Enchanting trainer: does it teach Enchanted Leather and Enchanted Thorium, and at what fee?
4. Tailoring trainer at 250-300: the list and the fees (Shadoweave Shoulders/Boots, Runecloth recipes).
5. Timbermaw quartermaster (Everlook or Felwood): Pattern: Mantle of the Timbermaw at Revered, for 4g?
6. Barkskin Burrow quartermaster: Mooncloth Reagent Bag at Honored?

Not a check: the Mooncloth cooldown is in the add-on's cooldowns export (spell 18560): ready 2026-12-08 05:33 local [ForeverTape].
