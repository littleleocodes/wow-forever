# Mage PvP: the community's builds (worked example, 2026-12-07)

This follows `_reference/pvp-community-method-draft.md` (approved 2026-12-07). It is the example for the rendered mage pages; nothing in `mage/pvp/` changes until the Delegator has read the rendered drafts.
Sources were read on 2026-12-07; all talent codes were decoded against our live trees (client 1.60.1.71309), and every build below is
legal. The three Wowhead pages are named "talent-builds-pve-dps", but each holds its own PvP section with its own calculator link. The
build counted is the one in that section, checked on 2026-12-07 by the link the section holds. The page's PvE builds are not counted.

**Hotfixes since the sources:**
- 12-01 (mage), in Blizzard's notes:
  - Fingers of Frost rolls once per Blizzard wave;
  - Frigid Power (Ice Barrier's Frost damage buff) can be dispelled;
  - Clearcasting and Arcane Blast fixes;
  - Stamina gives 15 health a point above 20.
- 12-04: no mage change.
- No 12-01 change touches a talent the builds below choose between. Frigid Power being dispellable makes Ice Barrier a little weaker
  against priests, shamans and warlocks (duel lab: +0.5 points of wins for Frost against Enhancement with the change, none against
  Shadow).
- Every Frost source but two predates 12-01: Forever Battlegrounds (12-02, checked 12-05) and LFCarry (12-03). Neither changed its
  build for it.

## The sources

| Source | Kind | Date | Builds | Counted |
|---|---|---|---|---|
| [Wowhead](https://www.wowhead.com/forever/guide/classes/mage/frost/talent-builds-pve-dps) (Frost, Porom) | guide, named author; calls it a starting spec, not an expert's | 11-30 | Frost 17/0/34, from the section headed "Best Frost Mage PvP Build" (the page's other builds are PvE) | yes |
| [Wowhead](https://www.wowhead.com/forever/guide/classes/mage/fire/talent-builds-pve-dps) (Fire, Foolipe) | guide, named author | 11-04 | Fire-Arcane 21/28/2 (PoM Pyroblast), from the section headed "Best Fire Mage PvP Build" | yes |
| [Wowhead](https://www.wowhead.com/forever/guide/classes/mage/arcane/talent-builds-pve-dps) (Arcane, Foolipe) | guide, named author | 11-18 | Arcane-Fire 32/19/0 ("Pyro PoM Pyro"), from the section headed "Best Arcane Mage PvP Build" | yes |
| [Skill-Capped](https://www.skill-capped.com/wowarticles/forever/guides/frost-mage-pvp-guide/talents/) | PvP specialist; no author named; tagged battlegrounds and duels | 11-29 | Frost 17/0/34 | yes |
| [RankedBoost](https://rankedboost.com/world-of-warcraft/forever/build/mage/frost-pvp/) | aggregator; talents listed, no link | 11-28 | Frost 17/0/34 | yes |
| [WoWForeverBuilds](https://wowforeverbuilds.com/pvp/mage) | fan theorycraft, older talent data | 11-16 (reviewed 11-01) | Frost 20/0/31, Fire 0/31/20, Arcane 32/0/19 | yes |
| [Forever Battlegrounds](https://foreverbattlegrounds.com/classes/mage/frost/) (Rag) | fan site, named author, sim-based | 12-02 | Frost 20/0/31 control, 20/0/31 carrier | yes (control); carrier as a mode variant |
| [DamageMeters](https://damagemeters.com/forever/builds/mage/60-pvp) | optimizer (its own score) | data 12-04 | Frost 20/0/31 | no (a model) |
| [LFCarry](https://lfcarry.com/guides/wow-forever-mage-pvp) | boost seller | 12-03 | splits only: 17/0/34, 0/21/30, 21/0/30 | no (seller, no talents) |
| [Elitist Gaming](https://elitistgaming.com/guides/wow-forever-talents/mage/frost) | boost and gold seller | 11-26 | Frost 20/0/31, partial | no |
| talentsforever.com | players' PvP tags | 11-04 | 3/5/43 (3 tags), the duel lab's field build | background |

Not read:
- Mobalytics: no mage PvP guide; its Frost guide is PvE.
- aotc.gg: refused automated reads (HTTP 429).
- Reddit: closed to our tools.
- Blizzard forums: no Forever mage PvP thread.
- Timesaver: a leveling build only.

## Frost: agreed (5 counted sources)

**The shape:** 17/0/34 in 3 of 5 (Wowhead, Skill-Capped, RankedBoost); 20/0/31 in 2 (WoWForeverBuilds, Forever Battlegrounds). Both
shapes share the same core; they differ in the last 3 points (Arcane mana and armor talents against more Frost damage).

**Core: all 5 sources.**

| Talents | Why people take them (our words; sources) |
|---|---|
| **Ice Block**, **Cold Snap**, **Ice Barrier** | The defensive chain. Ice Block is the emergency button; Cold Snap resets it and Frost Nova; Ice Barrier absorbs damage and keeps a cast from being pushed back (every source; Skill-Capped, WoWForeverBuilds) |
| **Shatter** 3, **Ice Lance**, **Fingers of Frost** 2, **Ice Shards** 5, **Improved Frostbolt** 5 | The burst. Freeze, then crit on the frozen target; Ice Lance hits hard on frozen targets and while moving; Fingers of Frost gives the frozen state without a freeze (Skill-Capped, Elitist, Forever Battlegrounds) |
| **Frostbite** 3, **Permafrost** 3 (2 in one) | Control. Chills can freeze, slows last longer: the kiting kit (Wowhead, RankedBoost) |
| **Improved Counterspell** 2 | A 4 s silence instead of 2 s: stops a healer or caster (every source; Skill-Capped) |
| **Arcane Concentration** 4-5 | Free casts; the Arcane points' main reason (Forever Battlegrounds, DamageMeters) |

**Near-core: 4 of 5.**
- **Improved Frost Nova** 2: more freezes for Shatter; Wowhead leaves it out, though its text names it.
- **Arctic Reach** 2: range on the freezes and slows.
- **Arcane Resilience** 2-3: armor from Intellect, against rogues and warriors (WoWForeverBuilds).
- **Arcane Subtlety** 2: harder to dispel, less threat.
- **Improved Channeling** 1-5: the cheap row-1 points.

**Flex, with the count:**
- **Improved Cone of Cold** 3 (3 of 5): melee-range damage.
- **Winter's Chill** 3-4 (3 of 5): a crit debuff on the target, now reworked.
- **Arcane Geometry** 2 (3 of 5): range.
- **Missile Barrage** 2 (3 of 5).
- **Precision** 3 (2 of 5): hit, so the control lands.
- **Arcane Meditation** 3 (2 of 5): mana.
- **Magic Absorption** 2 (2 of 5): resistances.
- **Frost Warding** 2 (2 of 5).
- **Wand Specialization** 2 (2 of 5).
- Arcane Impact and Arcane Blast (1 each).

**Lead build (the method's rule since 2026-12-07: the most PvP-focused named source within the most common shape):**
**Skill-Capped's 17/0/34** ([talentsforever](https://talentsforever.com/mage/60/050204220002--050531300121331231-12)). Against the
near-core it takes Improved Frost Nova at 1 of 2 and no Arcane Resilience; it takes Improved Cone of Cold 3 and Winter's Chill 3.
The other 17/0/34 builds:
- **Wowhead** ([link](https://talentsforever.com/mage/60/203204220002--050530300121331241-12)): no Improved Frost Nova; takes Arcane
  Resilience 3, Winter's Chill 4 and Improved Cone of Cold 3.
- **RankedBoost** ([link](https://talentsforever.com/mage/60/212224020002--253532300121301201-12)): the only build holding every
  near-core talent. It is an aggregator with no author, which says its content is projected, so it is counted and does not lead.

**The other shape, 20/0/31:**
- [WoWForeverBuilds](https://talentsforever.com/mage/60/0232250010023--250532200111321201-12) and
  [Forever Battlegrounds](https://talentsforever.com/mage/60/0530052000023--033532300101301231-12).
- It trades Winter's Chill, Arctic Reach or Improved Cone of Cold for Arcane Meditation 3 and Arcane Resilience 3: more mana and armor,
  less Frost damage.

**By mode:**
- **Battlegrounds.**
  - Skill-Capped's build is tagged for battlegrounds and duels alike.
  - Wowhead adds Improved Blizzard for large fights.
  - Forever Battlegrounds rates the mage a strong Warsong Gulch defender and a weak carrier. Its carrier variant
    ([link](https://talentsforever.com/mage/60/0530052000023--203032330121031241-12)) drops Ice Shards, Shatter and Improved Frostbolt
    for Frost Channeling, Improved Cone of Cold, Frost Warding and Arctic Reach: slows and survival over burst. It suggests carrying only
    when no druid, rogue or hunter is free.
- **Duels and world PvP.** The same build. No source drops Ice Block for duels.

**The duel lab's note.** Today's Frost duel build is 20/0/31, 45% of duels won
([link](https://talentsforever.com/mage/60/2122152000122--052510230120331201-12)).
- **Agrees** on the core burst (Shatter, Ice Lance, Fingers of Frost, Ice Shards, Improved Frostbolt), Improved Counterspell, Cold Snap,
  Ice Barrier and Improved Cone of Cold 3.
- **Blind spots:**
  - no Ice Block (5 of 5 take it);
  - Frostbite 1 against 3 (5 of 5 take 3);
  - no Improved Frost Nova (4 of 5).
  - The lab cannot value escapes and control outside one duel; the community's choice stands.
- **Measured points** (from the page's "talents real PvP rates" list):
  - Frostbite 1 -> 3: +0.2 points of duel wins;
  - Precision 2 -> 3: -1.2.
  - The lab's own extras: Frost Channeling 3 (0 of 5 sources take it) and Arcane Shielding 1 (0 of 5): mana and Mana Shield.
  - Options, never the build.

## Fire: thin (2 counted sources, no agreement)

| Build | Source | What it is for (the source's terms) |
|---|---|---|
| 21/28/2 [link](https://talentsforever.com/mage/60/050205220002201-35523001230103-002-12) | Wowhead (11-04) | Presence of Mind + Pyroblast burst with long-range Improved Fire Blast building Heating Up, Improved Scorch for long fights, Impact stuns; keeps Improved Counterspell |
| 0/31/20 [link](https://talentsforever.com/mage/60/-53503301200133101-2031323101013-12) | WoWForeverBuilds (theorycraft) | Fire burst with Frost control (Frostbite, Improved Frost Nova, Permafrost, Shatter, Ice Block); Impact and Blast Wave for area control |
| 0/21/30, split only | LFCarry (seller) | "Elemental control" for flag fights: Impact, Blast Wave, Ice Block, Shatter |

- **What both counted builds share:** Pyroblast, Heating Up, Improved Fire Blast, Impact 3, Ignite 5, Critical Mass 3.
- **Where they split:** Arcane (Presence of Mind, Improved Counterspell) against Frost (Ice Block, Frostbite, Shatter).
- No Forever PvP specialist covers Fire. LFCarry's tier list grades Fire C.
- **Duel lab:** 0/33/18, 40% of duels won; it holds the Frost-control side. It leaves out Ice Block, which its battleground version puts
  back.

## Arcane: thin (2 counted sources, no agreement)

| Build | Source | What it is for |
|---|---|---|
| 32/19/0 [link](https://talentsforever.com/mage/60/050205220102211531-505230012001--12) | Wowhead (11-18) | "Pyro PoM Pyro": control a target, hard-cast Pyroblast, then Presence of Mind into an instant Pyroblast or Arcane Wrath; Heating Up from long-range Fire Blasts; Impact; every 3 minutes, so cooldown-bound |
| 32/0/19 [link](https://talentsforever.com/mage/60/023025102102311531--2030323101013-12) | WoWForeverBuilds (theorycraft) | Presence of Mind and Arcane Power burst for duels with Frost control and Ice Block |
| 21/0/30, split only | LFCarry (seller) | Arcane Wrath and Presence of Mind burst on a Frost base |

- **What both counted builds share:** Presence of Mind, Arcane Power, Arcane Wrath, Arcane Mind 5, Arcane Instability 3, Arcane
  Concentration 5, Improved Counterspell 2.
- **Where they split:** Fire (Pyroblast, Impact) against Frost (Ice Block, Shatter).
- **Duel lab:** 33/7/11, 52% of duels won, the lab's best mage. It is closer to the Frost-side build, but it leaves out Ice Block,
  Impact and Improved Counterspell. The page lists Impact (+1.1) as a measured option.

## Arcea (his PvP spec since 2026-12-07)

His PvP spec: 16/0/34 at 59, 17/0/34 at 60 with Improved Counterspell 2
([link](https://talentsforever.com/mage/60/221215200002--052532330121301201-12)). Against the Frost sources:

- **He holds the whole core.** Ice Block, Cold Snap, Ice Barrier, Shatter, Ice Lance, Fingers of Frost, Ice Shards, Improved Frostbolt,
  Frostbite 3, Permafrost 3, Improved Counterspell 2 and Arcane Concentration 5.
- **He holds most of the near-core.** Improved Frost Nova 2, Arctic Reach 2, Arcane Subtlety 2 and Improved Channeling 2.
  - Arcane Resilience 1 against the sources' 2-3. Each rank is armor against melee.
- **Where he differs:**
  - **Frost Channeling 3** (no source takes it). It saves mana on Frost spells, which pays off in questing. The sources spend those
    3 points on Improved Cone of Cold 3 (3 of 5, burst at melee range) or Winter's Chill (3 of 5).
  - **Wand Specialization 2, Precision 2, Magic Absorption 1** (2 of 5 each). The 17/0/34 sources spend those on Arcane Geometry 2
    (range, 3 of 5) and Arcane Resilience (4 of 5).
- **In short:** his build is the community's Frost PvP build with 3-5 points moved from burst and range into mana. That fits his "PvP
  spec solo" use.
- **The user's pick (2026-12-07):** Frost Channeling 3 out, Improved Cone of Cold 3 in, matching the 17/0/34 sources on the one large
  point. His page carries the respec. The fight lab puts the cost at about 5% slower questing kills at 59-60, all from mana.
