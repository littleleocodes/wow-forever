# Consumables on every raid page: design note (draft for the Delegator, 2026-12-11)

The user's request (17:38, relayed): "a consumable list on each class and spec's raid page ... so you can get raid ready". Their follow-up (17:50) asked for a better-organised page. This note covers the design and the open questions. The sample is `consumables-fire-sample-1211.md`, in this folder. No renderer code is written yet.

## The Delegator's three questions

### 1. How was today's line chosen?

The November pass raced it; nobody set it by hand from the preset. That pass is the consumable pass of 2026-11-29 to 12-01: deep-runs/cons_pass_1129.py, then the second, third and fourth runs. Its combined report is deep-runs/m1125/cons-final-report-1130.md.

- **How each item was raced.** Every catalogue item that fits a spot was raced against the item there, on two seeds, in a full raid, with the training dummy shown alongside. An item was adopted only when it won on both seeds and cost no protected build anything.
- **The source rule.** Every item, the starting set included, had to pass it (consumable-sources.json, the reputations reachable now, recipes and drops).
- **Prices.** They come from the user's auction history (characters/cache/market-110.json).

Fire's three differences from the community preset:

| Today's item | Preset's item | Why |
|---|---|---|
| Lobster Stew | Runn Tum Tuber Surprise | Forever remade Lobster Stew to +28 spell damage. Runn Tum gives +15 Intellect. Raced in the first run: +1.75% / +1.75% on seeds 1 and 2. Runn Tum's recipe (Pusillin, Dire Maul) can be had; it simply loses. |
| Wizard Oil | Brilliant Wizard Oil | The Brilliant formula needs Honored with the Zandalar Tribe, which Forever does not have, and the auction house never listed the oil. With it gone, the third run raced the empty spot: Wizard Oil +1.85% / +1.85%. |
| Elixir of the Mongoose (added) | none | Added in the third run: +1.49% / +1.59%. The simulator gives its 2% crit to spells too. The Elixirs of the Owl, Sages, Whale and Grizzly give the same 2% crit and only one counts, so the page says "or". |

The preset's Mageblood Elixir went for the same Zandalar reason. The fourth run added Greater Mageblood Elixir, Forever's own: +0.26% / +0.21%.

### 2. What does each part cost, and when can it run?

- **A, candidates (read only).**
  - The simulator's catalogue at the pin holds 440 consumables in 13 kinds. I read it from the database; it takes minutes.
  - The community presets are already in specs.json and research/raid/consumables.md.
  - The outside sites: about 9 class pages a site, 3-4 sites (Wowhead Forever, Icy Veins and the others in the gear-list scan), one Wowhead page per 20 s. About 2-3 hours of my time and about 30-60 page reads in the user's Chrome. It needs no CPU for simulation.
  - It can run beside the gear run, which loses nothing. The one constraint is memory: on 2026-12-10, with the game and Chrome open, 3.6 GB of 32 was free, so I keep to one tab.
  - None of the outside consumables lists has been read yet. The gear scans read the sites' gear lists only.
- **C, prices (read only).**
  - market-110.json ends at 2026-12-09 21:53, 806 hourly snapshots.
  - Refreshing it from the duckdb is minutes, read-only, and never between :25 and :30.
  - Durations come from the simulator's spell data, for example: Flask of Supreme Power 2 h, Greater Arcane Elixir 1 h, Elixir of the Mongoose 30 min (it was 1 h in Classic), Greater Mageblood Elixir 30 min, Well Fed 15 min.
- **B, measurement (simulation).**
  - The November pass took about 11 hours for its first run alone, on 8 cores at Idle; the later runs added about as much again.
  - My estimate for 39 specs in today's True Pre-BiS sets, at full power:
    - remove-one for every spot, two seeds, 12,000 fights;
    - the "or" ties and the races of new candidates from A;
    - about 12-16 machine-hours in all.
  - It should run once the True Pre-BiS sets are final, which is after stage D (D can change a played effect item). That puts it after the gear run's stage D and before or beside E. Run inside the gear run's window, it would push the run back by those hours.
  - Tanks: the simulator measures threat and damage taken, and the November pass raced the tank entries on tank value. The same method works.
  - Healers: the healer lab plays mana potions (heallab/tables.py, POTION_*) and values stats through heal_values. Flasks, elixirs and food can be measured as their stats. Anything with a proc, and the runes, stay "not measured".
- **D, the pages.**
  - The renderer change itself is about half a day of work.
  - It cannot ride with Sunday's pages (2026-12-13) with B's numbers, because B is not run by then. Two ways:
    - (a) Sunday carries the new section with the November figures, labelled "measured 2026-11-24/30 in the older gear set" (the sample does this), and B updates the numbers in a later push.
    - (b) The section comes as its own push after B.
  - I recommend (b). (a) would print gains measured in older gear sets next to lists remade this week.

### 3. Which raids are open now?

- The open raids are Hyjal Summit, The Barrow Deeps and Onyxia's Lair, since 2026-12-09. Molten Core is not in Forever.
- The sources:
  - Blizzard's roadmap;
  - the user's own word in November: the raids "coming are the 3 you mentioned";
  - Wowhead Forever: on 2026-12-10 (refresh R1) it listed 22 Hyjal Summit items with boss kill counts, and Onyxia's loot, but nothing for The Barrow Deeps.
- For protection potions: Onyxia calls for Greater Fire Protection Potion. For Hyjal Summit and The Barrow Deeps there are no public fight logs (R1, 2026-12-10), so the page says the damage schools are not known yet. They get filled in when logs or Wowhead's boss pages show them.

## Scope (yours, with my changes)

- A, B, C, D as you wrote them.
- **Groups.**
  - Core: 1% or more.
  - Worth it: 0.3-1%, or free.
  - Marginal: under 0.3%.
  - The sample uses these lines. "Gain per gold" decides the order inside a group, and it only shows in the folded part.
- **What "per night" means.** A raid night is 3 hours and 8 boss pulls, with every buff kept up all night. Potions and runes count one per pull.
  - This is my assumption and it sets every quantity, so I need yours or the user's.
  - Fewer pulls give smaller numbers. Eating before bosses only means 8 Lobster Stew in place of 12.
- **A found while drafting.** In Forever's catalogue a mana gem shares its cooldown with the runes (conjured category 1153). For Fire, Mana Ruby ties the Demonic Rune within 0.1% in the November race, and it is free. The sample prints "Demonic Rune or your Mana Ruby", with Dark Rune (2.29 g) as the stand-in you can buy. Today's page names the Demonic Rune only.
- Alliance words only. No faction names apart from the supply faction a recipe needs (the Azeroth Commerce Authority).
- **Not in the model.** It covers protection potions per raid, healing potions, Limited Invulnerability, Free Action, bandages, class reagents (Arcane Powder, Light Feather; the other classes' ammunition, poisons, Symbols of Kings and the like), and conjured food and water. These are listed, never raced. Limited Invulnerability and Free Action are not in the simulator's catalogue at all.
- **Ruled out, as you wrote.** No outside text copied, nothing about the user's characters, no checklist or CheapBuy work.

## The layout (as you directed) and how I checked it

- **The sample's order.**
  1. Its own heading, "## Consumables: raid ready".
  2. A `> [!TIP]` box with the night's cost for the full set and the core set, the snapshot dates, and the night's definition.
  3. Three tables (Item, What it does, Gain (model), Price, Per night), each followed by a folded "Where they come from".
  4. A task-list shopping list.
  5. A folded table of "Not in the model".
  6. A folded "How this was chosen".
- **How I checked it.** I sent the file through GitHub's own renderer: the REST endpoint POST /markdown in gfm mode, with the repository as context, which is what renders a repository file. It stores nothing. The returned HTML has:
  - the alert as `markdown-alert markdown-alert-tip` with its "Tip" title;
  - 4 tables;
  - 5 `<details>` blocks, each with its `<summary>`;
  - 10 task-list checkboxes, rendered disabled, as in any repository file.
  The rendered file is in the scratchpad, if you want it.
- **Limits.** GitHub strips styling HTML, colour, and images from other sites; the sample uses none. The raid pages have no contents list. GitHub shows its own outline (the list button over a file) from the headings, so the new `##` heading appears there with no change. A hand-made contents list at the top of the 39 pages could be added if you want one.
- **Other sections that would gain from the same treatment** (no change now):
  - The gear lists. The 17-row tables carry their sources and "Currency" lines inline. A short table per list (Slot, Item, Enchant) with sources, second and third choices folded underneath would halve the visible length.
  - The "Notes on the lists". The Revelation hotfix note and the like fit a `> [!NOTE]` box.
  - The "Open in the simulator" paragraph. It is three very long links in running text; a folded block with one line per list would read better.
  - The enchants. The "A or B" ties fit a table column.

## Before any renderer code

1. Your answer on the night's definition, the group lines, and (a) or (b) for the push.
2. A (the outside-site read) and C (the price refresh) start now, as your brief allows: read-only, one Chrome tab, in the gaps between the gear run's stops.

## Added 2026-12-11 evening: the Delegator's decisions, and what moves when market.py reads the commodities

Decisions (Delegator, 17:52 and 17:53):
- Push (b).
- The night: 3 h, 8 pulls, our assumption.
- The groups: Core 1% or more; Worth it 0.3 to 1%, or free (the Mana Ruby); Marginal under 0.3%.
- A "Night cost" column.
- Gains are remove-one after B.
- Prices: the 72-hour median of the hourly lows, plus a "cheaper right now" line when the latest hour is more than a quarter under the median.
- Greater Mageblood Elixir: Friendly, not Honored. It is fixed in Sunday's consumables lines in stage E's wording, with no Horde names.

Samples:
- Fire: accepted as the damage layout.
- Protection warrior and Holy priest: drafts, in this folder.

Price reader: cons_prices_1211.py reads the user's scans plus the API's "auctions" and "commodities" files.

Every page figure that takes a price from characters/cache/market-110.json (written by market.py, which reads "auctions" only):
1. **raidsim/page-texts.json**, written by deep-runs/stage_e_texts_1208.py from a frozen copy of the cache (git show e1c35f3b) and printed by render_modes.page_text_lines:
   - the "**Consumables:**" line's prices on every raid page;
   - the hunter pages' bag and ammunition line (arrows and bullets are commodities);
   - the auction cost lines ("Auction cost lines": gear bought on the auction house).
   These move only when the text step is re-run on a new cache.
2. **gear_tables._live()**, read at every render:
   - the gear tables' "From" words for world drops and other auction-house buys (_ah_buy);
   - the 2nd and 3rd best columns' auction prices (_ah_copper).
   Gear is in the "auctions" files, so these move little. A commodity piece (none known in the lists) would move.
3. **characters/addon_guide.py**: GearCheck's guide flag "your realm lists it". Gear only.
4. **Off the pages**: characters/plan.py and item_pool.py (Arcea's checklist: consumables, reagents and the Buy step). They move at the next "refresh Arcea", which is the user's to ask for.
