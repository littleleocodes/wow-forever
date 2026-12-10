# Arcea: gold recipes re-priced after the profession hotfix (2026-12-09)

Replaces nothing: the 2026-12-07 draft (`arcea-gold-recipes-1207.md`) stays as it was; this file re-prices its list. A file only, not on the To-do tab or the checklist (the user, 2026-12-09).

**What is new**
- Reagents: the game's hotfix cache, push 114720 (Blizzard's profession hotfix of 2026-12-08): 119 Tailoring and Enchanting recipes read with fewer reagents than Blizzard's recipe API lists. Every other recipe is as in 1207 [client].
- Prices: AHCopy scan 2026-12-09 21:53, Insights export of 2026-12-09 16:25 (as they stood when this ran) [AH]. The 1207 list used the scan of 2026-12-07 13:04, so every margin moved with the market too, not only the hotfixed ones.
- The hotfixed recipes whose 1207 source was "Forever-new (source: web)" read **source not established**: reputation and writ marks were not looked up (the Delegator, 2026-12-09).
- Rules, arithmetic and tags as in 1207 (margin = usual sale x 0.95 minus materials at the cheapest of the auction house now, a vendor the add-on saw, or bolts from cloth) [model]. Insights' daily counts run high: plan on about a tenth.

## Recipes whose margin changed sign against 1207

| Recipe | Profession | 1207 margin | Now | Hotfixed | Sold a day | Listed |
|---|---|---|---|---|---|---|
| Mooncloth Bag | Tailoring | -3.1g | **+10.3g** | no (prices) | 48.0 | 52 |
| Runecloth Bag | Tailoring | -2.5g | **+3.0g** | yes | 117.0 | 344 |
| Cloak of Fire | Tailoring | -0.8g | **+1.5g** | no (prices) | 7.2 | 12 |
| Frostweave Gloves | Tailoring | -2.1g | **+1.1g** | no (prices) | 6.0 | 2 |
| Felcloth Pants | Tailoring | -0.6g | **+0.8g** | no (prices) | 37.0 | 50 |
| Felcloth Boots | Tailoring | -0.6g | **+0.6g** | no (prices) | 36.0 | 17 |
| Earthenweave Mantle | Tailoring | -0.1g | **+0.5g** | no (prices) | 12.0 | 21 |
| Mageweave Reagent Bag | Tailoring | -0.7g | **+0.2g** | yes | 53.0 | 43 |
| Dreambough Wand | Enchanting | +0.6g | **-0.2g** | no (prices) | 49.0 | 49 |
| Runed Stygian Leggings | Tailoring | +5.8g | **-4.2g** | no (prices) | 6.5 | 6 |
| Runed Stygian Boots | Tailoring | +5.4g | **-7.5g** | no (prices) | 8.0 | 5 |

25 more crossed zero by under 0.5g either way (price noise; in the JSON).

## The top of the list now: gold a craft

Every recipe with a positive margin, best first (top 30). Sold a day beside each, so a thin market shows.

| Recipe | Profession | Yellow | Materials | Sells (after the cut) | Margin | Sold a day | Listed | Known | Hotfixed |
|---|---|---|---|---|---|---|---|---|---|
| Belt of the Archmage | Tailoring | 310 | 427.1g | 640.9g | **+213.9g** | 17.0 | 3 | no |  |
| Gloves of Spell Mastery | Tailoring | 310 | 383.2g | 590.7g | **+207.5g** | 14.0 | 7 | no |  |
| Mantle of the Timbermaw | Tailoring | 305 | 257.8g | 374.5g | **+116.6g** | 14.0 | 4 | no |  |
| Mooncloth Circlet | Tailoring | 295 | 269.2g | 383.6g | **+114.3g** | 6.1 | 4 | no |  |
| Mooncloth Shoulders | Tailoring | 290 | 218.0g | 319.3g | **+101.3g** | 6.0 | 8 | no |  |
| Mooncloth Robe | Tailoring | 290 | 177.8g | 237.5g | **+59.7g** | - | 1 | no |  |
| Bottomless Reagent Bag | Tailoring | 315 | 186.4g | 242.2g | **+55.9g** | 5.2 | 8 | no | yes |
| Mooncloth | Tailoring | 270 | 1.2g | 53.4g | **+52.2g** | 585.0 | 471 | yes |  |
| Cloudy Stormsewn Cowl | Tailoring | 185 | 0.9g | 19.0g | **+18.1g** | 3.5 | 0 | no |  |
| Mooncloth Reagent Bag | Tailoring | 270 | 49.5g | 66.3g | **+16.7g** | 27.0 | 21 | no |  |
| Cenarion Herb Bag | Tailoring | 245 | 6.0g | 20.6g | **+14.5g** | 84.0 | 91 | no |  |
| Robe of Winter Night | Tailoring | 260 | 32.7g | 45.2g | **+12.5g** | 58.0 | 35 | no |  |
| Cloak of Warding | Tailoring | 295 | 55.7g | 67.9g | **+12.2g** | 11.0 | 6 | no |  |
| Inferno Gloves | Tailoring | 295 | 16.4g | 28.4g | **+12.0g** | 19.0 | 10 | no |  |
| Mooncloth Bag | Tailoring | 270 | 56.9g | 67.2g | **+10.3g** | 48.0 | 52 | no |  |
| Wisdom of the Timbermaw | Tailoring | 270 | 27.4g | 31.2g | **+3.8g** | 34.0 | 32 | no |  |
| Felcloth Bag | Tailoring | 260 | 28.5g | 32.2g | **+3.7g** | 44.0 | 7 | no |  |
| Runecloth Bag | Tailoring | 230 | 2.0g | 5.0g | **+3.0g** | 117.0 | 344 | yes | yes |
| Arcane Forge | Enchanting | 300 | 24.3g | 26.8g | **+2.5g** | 25.0 | 6 | no |  |
| Gilded Handwraps | Tailoring | 185 | 6.4g | 8.8g | **+2.4g** | 15.0 | 3 | no | yes |
| Earthenweave Leggings | Tailoring | 260 | 5.8g | 7.5g | **+1.7g** | 11.0 | 11 | no |  |
| Greater Eternal Wand | Enchanting | 285 | 9.7g | 11.3g | **+1.6g** | 6.3 | 2 | no |  |
| Loom | Tailoring | 300 | 1.6g | 3.2g | **+1.6g** | 147.0 | 238 | no |  |
| Earthenweave Gloves | Tailoring | 230 | 3.9g | 5.4g | **+1.6g** | 6.3 | 29 | no |  |
| Cloak of Fire | Tailoring | 250 | 11.1g | 12.6g | **+1.5g** | 7.2 | 12 | no |  |
| Azure Stormsewn Cowl | Tailoring | 185 | 0.9g | 2.1g | **+1.1g** | 25.0 | 22 | no |  |
| Cindercloth Cloak | Tailoring | 245 | 2.8g | 3.9g | **+1.1g** | 10.0 | 62 | no |  |
| Frostweave Gloves | Tailoring | 230 | 5.2g | 6.3g | **+1.1g** | 6.0 | 2 | no |  |
| Azure Stormsewn Epaulets | Tailoring | 185 | 0.7g | 1.7g | **+1.0g** | 16.0 | 16 | no |  |
| Earthenweave Boots | Tailoring | 240 | 5.6g | 6.5g | **+0.9g** | 8.9 | 24 | no |  |

## The hotfixed recipes on the list: materials before and after

Materials at today's prices both ways would need the 1207 script on today's scan; this column compares with the 1207 file (its prices). Margins are blank where the product has no sale history or a material has no price.

| Recipe | Profession | Materials 1207 | Now | Margin 1207 | Now | Sold a day | Known | Source |
|---|---|---|---|---|---|---|---|---|
| Dreamstaff | Enchanting | 31.3g | 38.9g | - | - | - | no | source not established |
| Enchant 2H Weapon - Mighty Spell Power | Enchanting | 386.2g | 203.3g | - | - | - | yes | source not established |
| Enchant Gloves - Arcane Power | Enchanting | 147.7g | 134.6g | - | - | - | no | source not established |
| Enchant Gloves - Holy Power | Enchanting | 147.7g | 134.6g | - | - | - | no | source not established |
| Enchant Gloves - Superior Strength | Enchanting | 312.2g | 279.6g | - | - | - | no | source not established |
| Enchant Necklace - Agility | Enchanting | 22.6g | 15.2g | - | - | - | no | source not established |
| Enchant Necklace - Deflection | Enchanting | 28.7g | 36.7g | - | - | - | no | source not established |
| Enchant Necklace - Healing Power | Enchanting | 16.7g | 16.5g | - | - | - | yes | source not established |
| Enchant Necklace - Spell Power | Enchanting | 26.1g | 28.3g | - | - | - | yes | source not established |
| Enchant Necklace - Strength | Enchanting | 17.4g | 22.3g | - | - | - | no | source not established |
| Enchant Weapon - Revelation | Enchanting | 12.9g | 13.3g | - | - | - | no | source not established |
| Idol of the Dream | Enchanting | 32.5g | 34.0g | - | - | - | no | source not established |
| Libram of Holy Alacrity | Enchanting | 32.3g | 33.3g | - | - | - | no | source not established |
| Libram of Invocation | Enchanting | 14.9g | 18.2g | - | - | - | no | source not established |
| Radiant Staff | Enchanting | 29.0g | 31.5g | - | - | - | no | source not established |
| Totem of Ancestral Protection | Enchanting | 12.9g | 13.5g | - | - | - | no | source not established |
| Totem of Thunder | Enchanting | 46.6g | 50.5g | - | - | - | no | source not established |
| Truesilver Conduit | Enchanting | 14.5g | 19.2g | - | - | - | no | source not established |
| Black Cord | Tailoring | 21.5g | 9.9g | - | - | - | no | source not established |
| Black Gloves | Tailoring | 13.3g | 8.9g | - | - | - | no | source not established |
| Black Handwraps | Tailoring | 7.8g | 6.0g | - | - | - | no | source not established |
| Black Sandals | Tailoring | 22.6g | 15.7g | - | - | - | no | source not established |
| Black Slippers | Tailoring | 8.3g | 6.0g | - | - | - | yes | source not established |
| Black Waistcord | Tailoring | 18.5g | 13.9g | - | - | - | no | source not established |
| Bottomless Reagent Bag | Tailoring | 719.9g | 186.4g | - | +55.9g | 5.2 | no | source not established |
| Fiery Cord | Tailoring | 28.2g | 12.2g | - | - | - | no | source not established |
| Fiery Gloves | Tailoring | 15.5g | 10.5g | - | - | - | no | source not established |
| Fiery Handwraps | Tailoring | 10.0g | 6.8g | - | - | - | no | source not established |
| Fiery Sandals | Tailoring | 30.5g | 18.1g | - | - | - | no | source not established |
| Fiery Slippers | Tailoring | 9.4g | 7.3g | - | - | - | yes | source not established |
| Fiery Waistcord | Tailoring | 25.2g | 16.2g | - | - | - | no | source not established |
| Filigreed Flame Circlet | Tailoring | 4.6g | 3.0g | - | - | - | no | source not established |
| Filigreed Flame Gown | Tailoring | 4.3g | 2.9g | - | - | - | no | source not established |
| Filigreed Flame Leggings | Tailoring | 4.6g | 2.9g | - | - | - | no | source not established |
| Filigreed Pearly Circlet | Tailoring | 4.8g | 3.1g | - | - | - | no | source not established |
| Filigreed Pearly Gown | Tailoring | 4.3g | 2.9g | - | - | - | no | source not established |
| Filigreed Pearly Leggings | Tailoring | 4.7g | 3.1g | - | - | - | no | source not established |
| Filigreed Pristine Circlet | Tailoring | 5.0g | 3.2g | - | - | - | no | source not established |
| Filigreed Pristine Gown | Tailoring | 4.4g | 2.9g | - | - | - | no | source not established |
| Filigreed Pristine Leggings | Tailoring | 4.8g | 3.1g | - | - | - | no | source not established |
| Filigreed Shadow Circlet | Tailoring | 4.9g | 3.5g | - | - | - | no | source not established |
| Filigreed Shadow Gown | Tailoring | 4.4g | 3.0g | - | - | - | no | source not established |
| Filigreed Shadow Leggings | Tailoring | 4.8g | 3.3g | - | - | - | no | source not established |
| Filigreed Shining Circlet | Tailoring | 5.1g | 4.3g | - | - | - | no | source not established |
| Filigreed Shining Gown | Tailoring | 4.4g | 3.3g | - | - | - | no | source not established |
| Filigreed Shining Leggings | Tailoring | 4.9g | 3.8g | - | - | - | no | source not established |
| Filigreed Silky Circlet | Tailoring | 5.5g | 3.9g | - | - | - | no | source not established |
| Filigreed Silky Gown | Tailoring | 4.6g | 3.2g | - | - | - | no | source not established |
| Filigreed Silky Leggings | Tailoring | 5.2g | 3.6g | - | - | - | no | source not established |
| Flame Circlet | Tailoring | 9.1g | 5.2g | - | - | - | no | source not established |
| Flame Gloves | Tailoring | 6.1g | 5.0g | - | - | - | no | source not established |
| Flame Gown | Tailoring | 13.3g | 9.8g | - | - | - | no | source not established |
| Flame Leggings | Tailoring | 17.4g | 9.9g | - | - | - | no | source not established |
| Flame Sash | Tailoring | 6.5g | 4.9g | - | - | - | no | source not established |
| Frothing Cord | Tailoring | 20.5g | 9.7g | - | - | - | yes | source not established |
| Frothing Gloves | Tailoring | 12.9g | 8.6g | - | - | - | no | source not established |
| Frothing Handwraps | Tailoring | 7.5g | 5.9g | - | - | - | no | source not established |
| Frothing Sandals | Tailoring | 21.4g | 15.5g | - | - | - | no | source not established |
| Frothing Slippers | Tailoring | 8.1g | 5.8g | - | - | - | yes | source not established |
| Frothing Waistcord | Tailoring | 17.5g | 13.6g | - | - | - | no | source not established |
| Gilded Cord | Tailoring | 21.4g | 10.1g | - | - | - | no | source not established |
| Gilded Gloves | Tailoring | 13.2g | 8.7g | - | - | - | no | source not established |
| Gilded Handwraps | Tailoring | 7.8g | 6.4g | +1.0g | +2.4g | 15.0 | no | source not established |
| Gilded Sandals | Tailoring | 22.5g | 16.0g | - | - | - | no | source not established |
| Gilded Slippers | Tailoring | 8.3g | 5.9g | - | - | - | yes | source not established |
| Gilded Waistcord | Tailoring | 18.4g | 14.1g | - | - | - | no | source not established |
| Golden Cord | Tailoring | 33.9g | 10.4g | - | - | - | no | source not established |
| Golden Gloves | Tailoring | 17.4g | 9.6g | - | - | - | no | source not established |
| Golden Handwraps | Tailoring | 11.9g | 7.0g | - | - | - | no | source not established |
| Golden Sandals | Tailoring | 37.0g | 17.4g | - | - | - | no | source not established |
| Golden Slippers | Tailoring | 10.4g | 6.9g | - | - | - | yes | source not established |
| Golden Waistcord | Tailoring | 30.9g | 15.5g | - | - | - | no | source not established |
| Mageweave Reagent Bag | Tailoring | 4.0g | 3.8g | -0.7g | +0.2g | 53.0 | no | source not established |
| Netherflame Cuffs | Tailoring | 31.1g | 13.2g | - | - | - | no | source not established |
| Netherflame Shoulders | Tailoring | 22.4g | 10.4g | - | - | - | no | source not established |
| Netherfroth Cuffs | Tailoring | 24.7g | 10.6g | - | - | - | no | source not established |
| Netherfroth Shoulders | Tailoring | 17.3g | 8.7g | - | - | - | no | source not established |
| Nethergeld Cuffs | Tailoring | 25.5g | 11.1g | - | - | - | no | source not established |
| Nethergeld Shoulders | Tailoring | 17.9g | 9.0g | - | - | - | no | source not established |
| Netherlight Cuffs | Tailoring | 42.6g | 13.3g | - | - | - | no | source not established |
| Netherlight Shoulders | Tailoring | 31.6g | 11.5g | - | - | - | no | source not established |
| Netherpearl Cuffs | Tailoring | 25.5g | 10.9g | - | - | - | no | source not established |
| Netherpearl Shoulders | Tailoring | 17.9g | 8.9g | - | - | - | no | source not established |
| Nethershine Cuffs | Tailoring | 35.8g | 11.3g | - | - | - | no | source not established |
| Nethershine Shoulders | Tailoring | 26.2g | 9.6g | - | - | - | no | source not established |
| Novice Ardent's Sash | Tailoring | 0.1g | 0.1g | - | - | - | yes | source not established |
| Pearly Circlet | Tailoring | 9.2g | 5.3g | - | - | - | no | source not established |
| Pearly Gloves | Tailoring | 6.1g | 5.0g | - | - | - | no | source not established |
| Pearly Gown | Tailoring | 13.4g | 10.0g | - | - | - | no | source not established |
| Pearly Leggings | Tailoring | 17.6g | 10.2g | - | - | - | no | source not established |
| Pearly Sash | Tailoring | 6.6g | 5.0g | - | - | - | no | source not established |
| Pristine Circlet | Tailoring | 9.4g | 5.4g | - | - | - | no | source not established |
| Pristine Gloves | Tailoring | 6.2g | 5.0g | - | - | - | no | source not established |
| Pristine Gown | Tailoring | 13.6g | 10.1g | - | - | - | no | source not established |
| Pristine Leggings | Tailoring | 17.9g | 10.2g | - | - | - | no | source not established |
| Pristine Sash | Tailoring | 6.7g | 5.0g | - | - | - | no | source not established |
| Radiant Cord | Tailoring | 41.9g | 12.3g | - | - | - | no | source not established |
| Radiant Gloves | Tailoring | 20.1g | 10.0g | - | - | - | no | source not established |
| Radiant Handwraps | Tailoring | 14.6g | 8.9g | - | - | - | no | source not established |
| Radiant Sandals | Tailoring | 46.5g | 18.1g | - | - | - | no | source not established |
| Radiant Slippers | Tailoring | 11.7g | 7.3g | - | - | - | yes | source not established |
| Radiant Waistcord | Tailoring | 39.0g | 16.3g | - | - | - | no | source not established |
| Runecloth Bag | Tailoring | 8.1g | 2.0g | -2.5g | +3.0g | 117.0 | yes | vendor |
| Runecloth Reagent Bag | Tailoring | 2.2g | 1.9g | +0.5g | +0.7g | 333.0 | no | source not established |
| Shadow Circlet | Tailoring | 9.3g | 5.6g | - | - | - | no | source not established |
| Shadow Gloves | Tailoring | 6.2g | 5.2g | - | - | - | no | source not established |
| Shadow Gown | Tailoring | 13.6g | 10.4g | - | - | - | no | source not established |
| Shadow Leggings | Tailoring | 17.8g | 10.7g | - | - | - | no | source not established |
| Shadow Sash | Tailoring | 6.7g | 5.2g | - | - | - | no | source not established |
| Shining Circlet | Tailoring | 9.5g | 6.1g | - | - | - | no | source not established |
| Shining Gloves | Tailoring | 6.2g | 5.4g | - | - | - | no | source not established |
| Shining Gown | Tailoring | 13.7g | 11.2g | - | - | - | no | source not established |
| Shining Leggings | Tailoring | 18.1g | 11.7g | - | - | - | no | source not established |
| Shining Sash | Tailoring | 6.8g | 5.6g | - | - | - | no | source not established |
| Silky Circlet | Tailoring | 9.8g | 5.8g | - | - | - | no | source not established |
| Silky Gloves | Tailoring | 6.4g | 5.3g | - | - | - | no | source not established |
| Silky Gown | Tailoring | 14.2g | 10.8g | - | - | - | no | source not established |
| Silky Leggings | Tailoring | 18.6g | 11.2g | - | - | - | no | source not established |
| Silky Sash | Tailoring | 7.0g | 5.3g | - | - | - | no | source not established |

Script: `deep-runs/arcea_gold_recipes_1209.py` (the 1207 script's rules, reagents from `characters/professions.hotfix_reagents`). Full table: `arcea-gold-recipes-1209.json`.
