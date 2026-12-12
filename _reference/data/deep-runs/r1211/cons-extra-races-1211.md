# Consumables, part A: what the outside lists name that our sets lack (2026-12-11)

These are B's extra races. Source: Wowhead Forever's 28 enchants-consumables guide pages, read 2026-12-11.
- The item ids linked outside each page's levelling and enchant headings are in ~/.wow-forever-tools/outside-lists/raw/2026-12-11/wowhead/consumables-pages.json (ids only).
- The comparison is in r1211/cons-outside-gap-1211.json and .txt, against each entry's specs.json consumables and November's pass record (cons-pass-1129.json).
- Icy Veins' Forever consumables pages, read the same evening: 25 of 28 (ids in ~/.wow-forever-tools/outside-lists/raw/2026-12-11/icy-veins/consumables-pages.json; the comparison in r1211/cons-outside-gap-iv-1211.json and .txt). The feral cat, bear and Survival pages are not at the slug pattern, so those three are still to find.
- The other sites (Conquest Capped's raid consumables guide, RankedBoost, Mobalytics and the rest of reference-outside-bis-sites) are still to read.

## What the pages name

| | Count |
|---|---|
| Distinct items named | 277 |
| In the simulator's consumable catalogue | 195 |
| Not in the catalogue | 82 |

Of the 82 not in the catalogue:
- Most are reagents and herbs named in the recipes.
- A few are utility items: Free Action, Limited Invulnerability, Swiftness, Invisibility and Living Action Potions, Arcane Bomb, Goblin Rocket Boots, Goblin Jumper Cables XL.
- Scroll of Cat Familiar (277493, mages) is not in the simulator, so it cannot be raced. It goes on the pages as "not in the model", with its tooltip.

Per page, three kinds of gap:
- **never raced**: the item appears nowhere in November's record;
- **raced in November**: the item is somewhere in the record (adopted elsewhere, held, tied, dominated, or out by the source rule);
- **ladders**: the low ranks the guides list by level (Minor and Lesser potions, Rough to Solid stones, low foods). These are not races.

## B's extra races, by class

Rows marked * also need their source checked before they can be adopted.

### Druid
- **Balance:** Dark Rune (20520) against the Demonic Rune; they share one cooldown.
- **Feral cat:**
  - Kreeg's Stout Beatdown (18284);
  - Dark Rune;
  - Dense Sharpening Stone (12404) against today's Dense Weightstone. The weapon decides which one fits.
- **Bear:**
  - **Elixir of the Phalanx (250329)\*** in place of the Elixir of Lesser Fortitude.
  - Elixir of Greater Fortitude (250335)\* in the same place.
  - Greater Stoneshield Potion (13455) against the Mighty Rage Potion. They share the potion cooldown, so this is a threat-or-survival pair.
  - Gordok Green Grog (18269), Elixir of Wicked Regeneration (250336)\*, Dense Sharpening Stone.

### Hunter
- Nothing new. The Goblin Sapper Charge is an explosive, and explosives are never in a page number (November's rule).

### Mage
- **Fire:** Scroll of Imbue Greater Flame (277500)\*. It is a weapon imbue (type 13) that may stack beside Wizard Oil: the warlock's Firestone sits in mhWeaponImbueId beside it.
- **Arcane, Frost:** Scroll of Imbue Precision (277502)\*, in the same field.
- **All three:** Dark Rune against the Mana Ruby and the Demonic Rune.

### Paladin
- **Retribution:**
  - Dense Weightstone (12643) against today's Shadow Oil;
  - Dark Rune;
  - Gordok Green Grog.
- **Protection:**
  - Elixir of the Phalanx\* and Greater Fortitude\* in place of Lesser Fortitude;
  - Greater Stoneshield Potion against the Major Mana Potion (a pair);
  - Wizard Oil (20750), Shadow Oil (3824) and Frost Oil (3829) in the empty weapon field;
  - Elixir of Wicked Regeneration\*, Dark Rune, Gordok Green Grog.

### Priest
- **Shadow:** Dark Rune.

### Rogue
- Nothing new apart from the protection potions, which go in the fold.

### Shaman
- **Enhancement:** Elixir of the Sages (13447, +18 Intellect and Spirit), and Dark Rune.
- **Elemental:** nothing new.

### Warlock
- **All three:** Dark Rune against the Demonic Rune.
- Elixir of Wicked Regeneration and the Elixir of Lesser Fortitude are survival only, so they go in the fold.

### Warrior
- **Arms:** Gordok Green Grog, and Troll's Blood Elixir (3826; it goes in the fold).
- **Fury:** Dense Sharpening Stone, if the new lists' weapons are blades (today's Dense Weightstone fits only blunt weapons).
- **Protection:**
  - Elixir of the Phalanx\* and Greater Fortitude\* in place of Lesser Fortitude;
  - Greater Stoneshield Potion against the Mighty Rage Potion (a pair);
  - a stone in the empty weapon field;
  - Shadow Oil and Frost Oil, Troll's Blood Elixir, Gordok Green Grog.

### Healers (no simulator entry: the healer lab)
The pages name items the healer sample lacks:
- Wicked Smoothie (249876, +20 Spirit food);
- Dark Rune and Demonic Rune;
- Kreeg's Stout Beatdown;
- the Owl and the Whale;
- Major Mender's Potion (250949, +88 healing; already in the sample's fold).

B gives each of them the lab's remove-one value.

## Findings

1. **November never raced the Elixir of the Phalanx for the tanks.**
   - The pass offered Phalanx and Greater Fortitude only as an extra elixir (add to schoolElixirId, or goblinSapper for the paladin).
   - They share the Health group with the Elixir of Lesser Fortitude the tanks hold, and the simulator stacks only one of a group. So every run was bit-identical, and the record files them under no_effect.
   - Neither was raced in Lesser Fortitude's place. The Phalanx's +500 armor has never been measured.
   - The scan of every entry's record finds this only in the three tanks' Health group: 12 rows (Minor, Lesser and Greater Fortitude, Fortitude, the Phalanx). No other "add" landed in no_effect while its group was already held.
2. **The Greater Stoneshield Potion (+2,000 armor) was never in a tank race.** The Delegator expected this.
3. **The stones follow the weapon.**
   - Stage A's lists may change a weapon's type: Fury's and the cat's Dense Weightstone fit only blunt weapons.
   - B checks every stone and oil against the weapon in the new True Pre-BiS set, through the simulator's TakesItem, before it races.
4. **Dark Rune was never raced.** It is named on 13 pages. The Fire sample's line "no gain over the Ruby" stands only for the Demonic Rune; Dark Rune joins the race.
5. **Lesser Mana Oil is +20 healing and +10 mana every 5 sec in Forever**, from the client's enchant as the catalogue carries it (effect 2625). Classic's oil gave +8 mana every 5 sec. The healer sample now reads about 87 healing power.
6. **Sacred Candle.** In Forever, Prayer of Fortitude, Prayer of Spirit and Prayer of Shadow Protection each buff all party and raid members for 1 hour. A night takes about 3 candles a prayer, at 10 s at reagent vendors (Classic's price).

## What Icy Veins adds

Icy Veins confirms Wowhead's leads: the Greater Stoneshield Potion and the stones for the Protection warrior, the imbue scrolls for the mages, Dark Rune for every mana user, and the Elixir of the Sages for Enhancement. It adds these:
- **Scroll of Imbue Greater Frost (277501)\*, Frost:** a type-13 weapon imbue (enchant 8717), the same kind as Greater Flame and Precision. B races all three scrolls for each mage entry.
- **Kreeg's Stout Beatdown (18284):** named on nearly every page. It gives +25 Spirit and -5 Intellect, and sits in the Rum group with Rumsey Rum Black Label, so only one counts.
  - It is raced where Spirit can pay: the caster entries, and the healers in the lab.
  - A tank keeps the Rumsey Rum's Stamina, which goes as a pair.
- **Major Troll's Blood Elixir (20004):** +20 health every 5 sec. November's source rule had it out (src False). It goes in the fold for tanks only, if a source exists now.
- **Dense Weightstone** for the Combat and Subtlety rogues, and **Dense Sharpening Stone** for Enhancement and Fury. Both follow the stone-against-weapon check.
- **Crystal Charge (11566):** an explosive, so it is never in a page number.
