# PvP builds from the community: the method (approved 2026-12-07)

For the Delegator's brief of 2026-12-07. The user's words: "I think we also need to do another look at PvP builds, I'm not sure if
simulated the builds is the correct method. I think we need to lean more heavily on community agreed builds and what people like and then
why they like them". Approved for all nine classes on 2026-12-07 (the user's answers in the Delegator's dialog: "Yes, all nine", and
for the lead build "PvP specialist's build"). The worked example is `_reference/pvp-community-mage-draft.md`.

## 1. Sources

- **Counted.** Forever-specific PvP builds with their full talents: a calculator link we can decode, or every talent with its rank.
  Each source is dated. We record whether it was written before or after the hotfixes that touch the class (12-01, 12-04, and later
  ones as they land).
- **Kinds**, recorded per source:
  - guide sites with a named author (Wowhead, Forever Battlegrounds);
  - PvP specialists (Skill-Capped);
  - aggregators (RankedBoost);
  - fan theorycraft (WoWForeverBuilds);
  - boost and gold sellers (LFCarry, Elitist Gaming);
  - optimizers (DamageMeters).
  - A seller's or an optimizer's build is shown, never counted: a seller writes to sell, and an optimizer is a model like our duel lab.
- **Copies** (the Delegator, 2026-12-07):
  - An identical build counts once, under the PvP specialist's source, else the earliest one; the copies are named beside it.
  - A build that differs from another by one or two moved points counts separately, and the page says "near copy of" the other.
  - A build counts only if it was read at its own page, never through a search summary or another site's listing.
  - When the identical build was first posted earlier than the counted page (WoWForeverBuilds' of 2026-09-17, during the beta), the
    row says so, so the reader knows the build predates launch although the page carrying it is newer.
- **Split builds** (the Delegator, 2026-12-07): a build with fewer than 30 points in every tree gets a hybrid PvP page of its own when
  (a) a named hybrid page already exists for that split and purpose, or (b) two or more countable sources post it as a build of its
  own. Otherwise it is a "not counted here" row on the page its author files it under. In every case the page its author files it
  under carries the row and a sentence pointing to where it is counted (the hunter's Survival page). A hybrid page with fewer than
  three counted sources is thin like any other. A split that shares its trees with a named hybrid of another purpose gets a name of
  its own (the priest's Discipline-Holy (healer), not Smite).
  "As a build of its own" in (b) means the same split and the same purpose in the sources' own terms: two sources posting the same
  trees for different purposes do not add up (the Delegator, 2026-12-07). The paladin's RankedBoost 24/27/0, a healer filed as Holy,
  and Wowhead (Riyani)'s 23/28/0, a Holy Shock burst off-healer filed as Protection, are two "not counted here" rows, each naming the
  other so that a reader looking for the split finds both and sees what separates them. Re-checked when a third source posts a
  Holy/Protection split.
- **Shapes tied on the count** (2026-12-07): when no shape is taken by more counted builds than another, the lead rule's second step
  decides among all the tied shapes (the most PvP-focused named source, then the newer).
  - A build given as a split only (no talents) is shown and not counted.
- **What "decoded" checks.** Each counted build's talent code (or its listed ranks) is read against our live trees (today client
  1.60.1.71309), then checked:
  - every talent exists with a legal rank;
  - the tier gates (5 points a row) and prerequisites hold;
  - the points add up to 51 at 60;
  - where the source lists ranks in its text, the decoded ranks match them.
  - A source whose talents no longer fit the live trees (a removed talent, a moved one, a wrong total) is marked and not counted, never
    mapped by guess.
  - Mage, 2026-12-07: all 11 source builds passed. WoWForeverBuilds' calculator uses the same talent order as the live trees: no
    mapping, and its decoded ranks match the ranks it lists. Its warning that it was built on older talent data concerns what the
    talents did then; no talent it takes changed its rank count or position.
- **A guide's section.** A page that holds PvE and PvP builds counts only the build under its PvP heading, named in the source table.
- **talentsforever.com**:
  - its PvP tags (players' own tags, counted when someone reads them on the site);
  - its pick rates by lead tree, which say what players plan, not what they play.
  - Its public popular list carries no mode, so on its own it is no PvP source.
- **Forums and Reddit.** Read where they can be reached. Reddit is closed to our tools, and the Blizzard forums had no Forever mage PvP
  thread on 2026-12-07. Ranked players' posted builds count like a guide's when they give the full talents.
- **Background only.** Classic, TBC and WotLK builds, as `pvp-expansion-builds.json` already treats them.
- **Where sources are thin.** A spec with fewer than three counted Forever sources says so at the top. Its "community build" is then
  marked thin, not agreed.

## 2. Agreement

- Per spec, every counted build's talents are lined up. The page shows:
  - **the shape**: which split most sources take, N of M (Frost: 17/0/34 in 3 of 5, 20/0/31 in 2);
  - **the core**: talents every counted source takes;
  - **the near-core**: talents all but one take;
  - **the flex**: the rest, each with its count.
- **The lead build** (the user, 2026-12-07: "PvP specialist's build"): within the shape most counted sources take, the build from the
  most PvP-focused named source leads. The order of kinds: PvP specialists (Skill-Capped), then guide sites with a named author
  (Wowhead, Forever Battlegrounds), then fan theorycraft. Aggregators (RankedBoost) are counted but never lead. Where the lead build
  leaves out a core or near-core talent, the page says so next to it. The lab never picks between community builds.
- **A real split** (two shapes with two or more sources each, built for different things) shows both. It says what each is for, in the
  sources' terms: battleground carrier against defender, burst duelist against control.

## 3. Why people take them

- Per core cluster and per flex choice, the reason the sources give: control, escape, burst, mana, survival, group utility, a matchup.
  Each reason is in our own words with its source named. No guide text is copied.
- A reason no source gives is marked as ours.

## 4. By mode

- Battlegrounds, world and group PvP, duels: what the sources say changes between them (a carrier variant, Improved Blizzard for large
  fights, Ice Block kept in every mode).
- The user plays "Both about equally" (battlegrounds and duels/world), so the page leads with the build that serves both and names the
  mode variants.

## 5. The duel lab's place

- **It no longer picks or replaces a PvP build.** Each community build gets one "duel lab" note:
  - the win rate against the field;
  - where the lab agrees;
  - where it disagrees, classed as:
    - **a blind spot**: Ice Block, a defensive or escape talent the lab cannot value, or a battleground tool. The community's choice
      stands with no cost shown. In the tools: a talent the stats model's class audit files as defense, escape, control, resistance,
      movement, stealth or dispel (`pvp_community.BLIND_KINDS`).
    - **a measured point**: the talent's measured cost or gain in duels, given as an option ("the lab finds +x% duel wins with ...").
      It is never the page's build.
- **Where the lab's own build wins duels the community's build loses**, the page gives one line of cause from the duel profiles
  (`duellab/duel_profile.py`: casts, seconds inactive, damage a second), or "cause not examined" (the Delegator, 2026-12-07).
- **The lab's own best build moves to research.** It stays in `research/pvp/` as "what the duel lab plays", next to the field's results.

## 6. What stays

- Each spec plays its own rotation and its signature spells (the light PvP signature rule stays).
- Ice Block, Divine Shield and other defensives are never dropped on a duel score.

## 7. Freshness

- Each counted source carries its date and the hotfixes since it was written.
- A hotfix that changes a talent or a spell a community build relies on marks that build **"written before the <date> changes"**,
  naming the change. The lab, or our own reading of the change, can say whether it matters. The build is not replaced until sources
  written after the change exist.
- The mark is by build first (the Delegator, 2026-12-07): with the class's changed talents listed (`changed_talents`), a build is
  marked only when it holds one of them (the priest's 12-04 tuning: Shadow Weaving and Improved Mind Flay; a Discipline build with
  Shadow points that holds neither is not marked). Without the list, or for a source with no build, the class's date applies, and a
  spec its tuning left alone may set its own (`changed_on`, null: nothing to mark).
- Four states, by the author's own text first (the Delegator, 2026-12-07):
  - **written after** only when the author's text gives the new numbers or names the change (`after_text`);
  - **written before** when the text gives the old numbers (`before_change`), whatever date the page carries, or the page is dated
    earlier;
  - **page modified after the changes; not known whether the build was revised** when the page is dated or modified after the
    change (`after_change`: its modified time) and the text shows neither. A modified time shows the page was touched, not that the
    build was revised (Wowhead's Marksmanship page of 2026-12-04 23:10, its pages of 12-05 and 12-06, Forever Battlegrounds' hunter
    pages of 12-05);
  - **dated the day of the changes: not known whether written before or after** otherwise.
  A source with no build carries no mark of the last two kinds.
  - A site-wide line or embedded tooltips are no evidence (corrected 2026-12-07). Forever Battlegrounds' "Game data: live client
    1.60.1.71309 with the 4 December hotfixes" sits on its warrior pages dated 27 November too, and its talent tooltips come from
    that data and update by themselves. Fifteen sources had been marked "written after" on that line alone (rogue, priest, shaman).
    By the authors' text: the rogue's Assassination and Combat pages (Mutilate +20%, Aggression 15%, Dual Wield Specialization 50%)
    and the paladin's Holy and Protection pages (Oath of Light 400/115/230, Improved Righteous Fury 9%) were written before; the
    rogue's Subtlety page says nothing either way (same day: not known); the priest's and shaman's pages of 2026-12-02 take their
    date.
- Classes whose PvP moved on 12-04 (rogue, hunter, Shadow priest, shaman, paladin) start with that mark on every source older than the
  change.
- The pages say when the sources were last checked. A re-check happens at every class-tuning hotfix and at least once a month.

## 8. All nine classes, after the format is approved

- **Order:**
  1. the classes whose PvP moved on 12-04: rogue, hunter, priest (Shadow), shaman, paladin;
  2. then warrior, warlock, druid;
  3. the mage is done (this example).
- **Per class:**
  - sources read in parallel and decoded, about 30 min;
  - the count and the reasons, about 30-45 min;
  - the duel-lab notes, from the existing records, about 15 min.
  - About 1.5-2 hours a class, about 12-16 hours for eight classes, run behind re-pin stage C.
- **Then the code, about half a day:**
  - a hand-kept `pvp-community.json` (sources, dates, decoded builds, reasons);
  - `render_pvp_pages.py` leads with the community build and the duel lab's note;
  - `page_lint` reads the new links;
  - then the regen and the user's read.
- **Thin specs.** Fire and Arcane mage are expected, and likely several hybrid or healer PvP specs: few Forever sources today. They get
  the "thin" mark, and they are re-checked as guides appear.
