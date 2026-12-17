# Affliction Warlock — Leveling (solo)

[Warlock](../README.md) > [Leveling (solo)](README.md) > Affliction

> **2026-12-10:** Blizzard's hotfixes of 2026-12-08 and 2026-12-09 cut pets' auto attack damage by 17%; logs show it at level 60; no log of a pet below 60 has been published, so that it applies while leveling is taken from the notes, not measured.

**✅ Recommended** for leveling (the best warlock spec here, or within 3% of it).

**Leveling from level 1?** [The rotation level by level](affliction-by-level.md): what to press as each spell and talent arrives. [Your keys and macros](keybinds.md).

**[Affliction — Leveling (35/14/2)](../research/leveling/builds/affliction-open-leveling.md)** (35/14/2) — [open the talent tree](https://talentsforever.com/warlock/60/25510020135011351-00450302-101-12)

**Points the fight lab measures at nothing:** **Bane** (1), **Curse of Exhaustion** (1) and **Destructive Reach** (1) do nothing here, and no more useful legal talent was found for their points.

> 🔬 Derived build: found by this project's open leveling search (every legal build, no tree rule, in the fight lab, this project's leveling simulator; the winner picked by a race at levels 20-60). A model of the beta, to check at launch.

**Signature spells:** 95% of the damage at level 60 in the fight lab comes from the spec's core spells (Corruption, Bane of Agony, Siphon Life, Wrack; this build never casts Drain Life, Drain Soul). The spec's rule: at least 50%; **Corruption**, **Bane of Agony** cast at level 60.

## How to play

**Before the fight:** **Demon Skin** (**Demon Armor** from level 20) up, **Summon Voidwalker**. Send the Voidwalker in first and let it hold the mob with **Torment**. Open with **Amplify Curse** whenever it is ready: it makes that fight's **Bane of Agony** 50% stronger.

**In the fight**, top to bottom:

1. **Corruption**, **Bane of Agony** and **Siphon Life** once each, none of them on a mob below about a third of its health; **Corruption** only while you have more than 15% mana.
2. **Immolate** only on a mob above about half its health and while you have more than half your mana (from **Wrack** on, that mana goes to **Wrack**).
3. With **Wrack**: channel it once **Corruption** is up, on a mob above a quarter of its health.
4. Your wand while the dots finish the mob, never **Shadow Bolt**: the fight lab levels faster without it, since its mana costs more time than it saves.
5. **Drain Life** whenever you drop below 60% health, and in place of the wand while you are below 85%.
6. **Life Tap** in a fight only when your mana is down to about 15%, you stay above 60% health after it and the mob is not nearly dead.
7. If a mob reaches you: **Death Coil** below 60% health; otherwise keep casting (never **Fear** it) until the Voidwalker's **Torment** takes it back. Your Healthstone below 35% health.

**Between fights:** **Life Tap** back to 70% mana while your health stays above 60%, heal the Voidwalker with **Consume Shadows** (or **Health Funnel**) when it is below 60%, eat only below 55% health, and drink only below 15% mana (when you are too hurt to **Life Tap**). Whenever you sit down to drink, also eat if your health is not full, and whenever you sit down to eat, also drink if your mana is not full: no extra time (the tuned rules do it). Stand up once the bar you sat down for is full.

## Why this rotation

Affliction levels on its damage-over-time spells and the wand while the Voidwalker holds the mob: **Corruption**, **Bane of Agony** and **Immolate** on a healthy mob (**Siphon Life** from level 34), the wand while they finish it, **Drain Life** when you are hurt, and from level 40 **Wrack**, channelled once **Corruption** is up. No **Shadow Bolt** and no **Fear**.

**Why it works**

- Send the Voidwalker in first: its **Torment** holds the mob while you stand at range. **Suppression** (levels 12-15 and 31) gives 5% hit and cuts your threat by 20%, so the Voidwalker keeps the mob. **Amplify Curse** (level 20) goes on whenever it is ready (3-minute cooldown): it makes that fight's **Bane of Agony** 50% stronger.
- No **Shadow Bolt** once you own a wand. The re-tune of 2026-11-16 measured kills about a quarter faster without it at levels 20 and 30 (23.5 against 30.6 seconds at 20), and a check at level 10 found 15%. While the Voidwalker holds the mob, a bolt hardly shortens the fight: the dots and the wand kill it in about the same time. But it triples the mana a kill costs, and drinking that back took 3 seconds a kill at level 10 and 7 to 10 seconds at 20 and 30 in the fight lab.
- **Corruption**, **Bane of Agony** and **Siphon Life** (level 34) go on once each, none of them on a mob below about a third of its health: it dies before the spell pays for its mana. **Corruption** goes on only while you have more than 15% mana. **Immolate** only on a mob above about half its health, while you have more than half your mana: without bolts that is nearly every mob until 40, and from 40 **Wrack** spends that mana and the fight lab no longer casts it.
- **Wrack** (level 40, changed by the hotfix of 2026-11-10) is a 6-second channel of Shadow damage, 60 a second at level 60, that makes your **Corruption**, **Bane of Agony** and **Siphon Life** tick twice as fast while you channel it. Channel it once **Corruption** is on a mob with more than a quarter of its health, at any mana: the re-tune of 2026-12-04 dropped the old rule (only above 30% of your mana), about 2.8% faster per kill on two seeds. **Soul Siphon** (levels 32-33 and 41) adds 12% to it for each of your other Affliction effects on the mob, up to 36%. **Wrack** is the build's most valuable talent at 60: about 8.2 seconds a kill in the open search of 2026-12-04 (client 1.60.1.71139), then **Siphon Life** (1.5) and **Suppression**'s five points (1.4).
- **Drain Life** below 60% health, and in place of the wand below 85%. **Life Tap** in a fight only when your mana is down to about 15% and you stay above 60% health; between fights tap back to about 70% mana, and eat only below 55% health. Whenever you sit down to drink or eat, do both while the other bar is not full: it costs no extra time (the tuned rules of 2026-11-17).

**Caveats**

- No **Curse of the Elements** while leveling: the re-tune of 2026-11-04 measured about 3% faster per kill without it (a global cooldown and mana on a mob that dies quickly), and the re-tune of 2026-11-16 kept it off.
- No **Fear**: with the Voidwalker holding the mob the fight lab hardly needs it, and the re-tune measured kills about 0.7% faster without it over levels 20-60. At level 8, before the Voidwalker, dotting and wanding a mob that reaches you was 3% faster than fearing it. Keep it for a pull that brings a second mob.
- This build has no Soul Link. Its 14 Demonology points (levels 42-43, 45-50, 53-56 and 59-60) are for the Voidwalker and for you: **Unholy Power** adds 10% to its damage, **Improved Voidwalker** makes **Torment** and **Consume Shadows** 30% stronger, **Demonic Energies** heals it for 15% of your spell damage and gives it all the mana of each **Life Tap**, and **Demonic Embrace** adds 12% to your Stamina. **Bane** (58) takes 0.1 seconds off **Immolate**'s cast. **Destructive Reach** (51), **Curse of Exhaustion** (52), a curse this list does not cast, and **Grim Reach** (57) close the build, and the fight lab measures them at about nothing. The leveling filler passes of 2026-11-20 to 2026-11-23 moved the points that measured nothing at all into these, no slower in the fight lab.
- Without **Shadow Bolt** Affliction spends little mana: the fight lab drinks well under a second a kill. When you are too hurt to **Life Tap**, drink below 15% mana.
- When a mob reaches you: **Death Coil** (level 42) if you are below about 60% health (it heals you for its damage); otherwise keep dotting and wanding, with **Drain Life** when you are hurt, until the Voidwalker's **Torment** takes it back.

**When to change it**

- Finish a nearly dead mob with the wand; start no new spell on it.
- No wand yet (the first levels): **Shadow Bolt** fills until you buy one.
- A second mob joins: **Fear** it (or **Banish** a demon or an elemental) and keep dotting the first; the single-mob list does not cover it.
- Below about a third of your health with a mob on you, use a Healthstone (**Create Healthstone** between fights).
- If the Voidwalker dies, summon a new one before the next pull rather than fight without your tank, and heal a hurt one between fights with **Consume Shadows** (not usable in combat) or **Health Funnel**.

## Talents while leveling

One point per level from 10, in this order:

| Levels | Talent | Points |
|---|---|---|
| 10-11 | Improved Life Tap (Affliction) | 2 |
| 12-15 | Suppression (Affliction) | 4 |
| 16-19 | Improved Corruption (Affliction) | 4 |
| 20 | Amplify Curse (Affliction) | 1 |
| 21-22 | Improved Bane of Agony (Affliction) | 2 |
| 23 | Improved Corruption (Affliction) | 1 |
| 24 | Pandemic (Affliction) | 1 |
| 25-27 | Malevolence (Affliction) | 3 |
| 28 | Pandemic (Affliction) | 1 |
| 29 | Malevolence (Affliction) | 1 |
| 30 | Pandemic (Affliction) | 1 |
| 31 | Suppression (Affliction) | 1 |
| 32-33 | Soul Siphon (Affliction) | 2 |
| 34 | Siphon Life (Affliction) | 1 |
| 35-39 | Shadow Mastery (Affliction) | 5 |
| 40 | Wrack (Affliction) | 1 |
| 41 | Soul Siphon (Affliction) | 1 |
| 42-43 | Demonic Embrace (Demonology) | 2 |
| 44 | Malevolence (Affliction) | 1 |
| 45-48 | Unholy Power (Demonology) | 4 |
| 49-50 | Demonic Energies (Demonology) | 2 |
| 51 | Destructive Reach (Destruction) (no effect in the fight lab; the talent order needs a point here) | 1 |
| 52 | Curse of Exhaustion (Affliction) (no effect in the fight lab; the talent order needs a point here) | 1 |
| 53-55 | Improved Voidwalker (Demonology) | 3 |
| 56 | Demonic Embrace (Demonology) | 1 |
| 57 | Grim Reach (Affliction) | 1 |
| 58 | Bane (Destruction) (no effect in the fight lab; the talent order needs a point here) | 1 |
| 59 | Demonic Embrace (Demonology) | 1 |
| 60 | Unholy Power (Demonology) | 1 |

## The numbers

| Level | Seconds per kill (same-level mobs, eating and drinking included) | In good Forever gear |
|---|---|---|
| 20 | 27 | 18 |
| 30 | 33 | 20 |
| 40 | 33 | 24 |
| 50 | 30 | 23 |
| 60 | 28 | 23 |

**In good Forever gear**: the same build in the best greens and blues Forever's own item list offers at each level (its random-suffix greens such as "of Frozen Wrath" included, which the fight lab's standard Classic-style gear leaves out), raced the same way (`characters/forever_race.py`, 3,000 fights x 2 seeds, levels 20-60) and scaled to this page's numbers. How much faster depends on the spec: compare the two columns. A "-" marks a build that race has not run (it ran on 2026-11-13, on that day's fight lab; a pick made since has no row yet). The ranking stays on the standard gear, the same gear for every spec; real gear sits in between.

## Other builds of this spec

- [Affliction — Leveling (33/6/12)](../research/leveling/builds/affliction-leveling.md) (33/6/12, 37 s per kill, level-weighted) — [open the talent tree](https://talentsforever.com/warlock/60/0550032013500135-00050001-0055002-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427). Simulations, not in-game measurements. Between fights, your own health and mana regeneration keeps running while you eat and drink, as on Classic's servers; not yet checked against a Forever combat log. Do not hand-edit.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

