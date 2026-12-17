# Beast Mastery Hunter — Leveling (solo)

[Hunter](../README.md) > [Leveling (solo)](README.md) > Beast Mastery

> **2026-12-10:** Blizzard's hotfixes of 2026-12-08 and 2026-12-09 cut pets' auto attack damage by 17%; logs show it at level 60; no log of a pet below 60 has been published, so that it applies while leveling is taken from the notes, not measured.

**Leveling from level 1?** [The rotation level by level](beast-mastery-by-level.md): what to press as each spell and talent arrives. [Your keys and macros](keybinds.md).

**[Beast Mastery — Leveling (32/17/2)](../research/leveling/builds/beast-mastery-open-leveling.md)** (32/17/2) — [open the talent tree](https://talentsforever.com/hunter/60/5320001505021251-0053521001-2-12)

**Points the fight lab measures at nothing:** **Endurance Training** (3) only counts toward the points the tree needs before **Bestial Swiftness**; **Bestial Swiftness** (1) is needed for **Intimidation**.

> 🔬 Derived build: found by this project's open leveling search (every legal build, no tree rule, in the fight lab, this project's leveling simulator; the winner picked by a race at levels 20-60); it beat the hand-made build (Beast Mastery), which stays below as the alternative. A model of the beta, to check at launch.

**Signature spells:** 36% of the damage at level 60 in the fight lab comes from the spec's core spells (your pet). The spec's rule: at least 30%; **Bestial Wrath** cast at level 60.

## How to play

**Before the fight:** Pet out (a cat), **Aspect of the Hawk** up. Send the pet in first and let it hold the mob.

**In the fight**, top to bottom:

1. **Hunter's Mark** while the mob has more than 30% of its health, **Serpent Sting** while it has more than 40%.
2. **Bestial Wrath**, **Intimidation** and **Rapid Fire** at the start when they are ready.
3. **Aimed Shot** whenever it is ready while the mob has more than 35% of its health.
4. No other shots on a single mob: the fight lab levels faster skipping **Arcane Shot** and **Multi-Shot** and keeping the mana.
5. **Auto Shot** does the rest. Keep your distance: the bow cannot fire within 8 yards. **Mend Pet** when the pet drops below a third of its health.
6. If a mob reaches you: **Feign Death** to send it back to the pet; when that is on cooldown, **Mongoose Bite** after a dodge, **Raptor Strike** and **Wing Clip** until the pet takes it back.

**Between fights:** Mend the pet below half its health, drink below 15% of your mana, eat below 65% of your health. Whenever you sit down to drink, also eat if your health is not full, and whenever you sit down to eat, also drink if your mana is not full: no extra time (the tuned rules do it). Stand up once the bar you sat down for is full.

## Why this rotation

Beast Mastery levels with the cat as the tank: it holds the mob while **Auto Shot**, **Serpent Sting** and **Aimed Shot** kill it from range. The build puts its first 31 points into the pet (**Deadly Aspects** from level 10, **Unleashed Fury** at 20, **Ferocity** at 25, **Bestial Wrath** at 40) and then adds Marksmanship's crit and cheaper shots. Your job is to keep the mob on the pet and to spend mana only where it shortens the fight.

**Why it works**

- Send the pet first, then **Hunter's Mark** and **Serpent Sting**. In the fight lab the cat Growls every 5 seconds and keeps the mob until your threat passes 130% of its own, so two cheap openers give it a head start; the lab casts the mark only while the mob has more than 30% of its health and the sting while it has more than 40%.
- **Aimed Shot** (from level 20) is your only cooldown shot on a single mob, cast while the mob has more than 35% of its health: below that, **Auto Shot** and the pet finish the mob, which the fight lab's tuned rules (2026-11-15) measured slightly faster. The rules never cast **Multi-Shot** (it shares the cooldown) or **Arcane Shot**: their mana is worth more as fewer drinks between pulls. This build has no **Summon Hawk** point (the rules switch the hawk off as well).
- The pet talents come first: **Deadly Aspects** (levels 10-14), **Unleashed Fury** (20-24), **Ferocity** (25-29) and **Bestial Discipline** (30-31, half your mana regeneration keeps running while you cast). In the fight lab's removal runs at 60 (seconds a kill costs without the talent) **Unleashed Fury** is worth about 1.0 second, **Bestial Discipline** about 0.9, **Efficiency** (46-50) about 0.8 and **Ferocity** about 0.7: the build's four most valuable talents. **Trueshot Aura** (56) is a buff you cast in Forever: keep it on.
- **Rapid Fire** (26) at the start of a fight whenever it is ready (a 5-minute cooldown until **Rapid Killing** at 60 takes a minute off); **Intimidation** (34) and **Bestial Wrath** (40) likewise, the pet's stun and rage at the pull. **Bestial Wrath** has a 2-minute cooldown, so it goes on the first pull and then again every few pulls.
- At 60 the pet is about a third of your damage (35% in the fight lab) and your shots most of the rest. The bow cannot fire within 8 yards: if the mob ends up next to you while the pet holds it, step back rather than melee.
- **Mend Pet** when the pet drops below about a third while it holds the mob, and between fights below half. A dead pet costs a **Revive Pet** before the next pull and your **Focused Fire** bonus until then. Between fights the lab drinks below 15% of your mana and eats below 65% of your health: the tuned rules of 2026-11-15 drink this late, since fewer stops measured slightly faster. Whenever you sit down to drink or eat, do both while the other bar is not full: it costs no extra time (the tuned rules of 2026-11-17).

**Caveats**

- **Intimidation** is the point that opens **Bestial Wrath**: cast on its own it measured slightly slower in the fight lab (about 0.2 seconds a kill), and **Bestial Wrath** itself is worth about 0.2. **Endurance Training**, **Bestial Swiftness** and **Spirit Bond** measured nothing at 60 (a sturdier, faster, self-healing pet; the lab's pet rarely dies).
- A mob that turns on you: **Feign Death** sends it back to the pet; while it is on cooldown, **Mongoose Bite** after a dodge, **Raptor Strike** and **Wing Clip** until the pet's Growl takes the mob back.
- Several mobs at once: **Multi-Shot** and **Volley** (from level 40; a 6-second channel with no cooldown in Forever) are your area damage.
- **Improved Tracking** (levels 57-58, 3 points) adds 1% a point, and only against the creature type you are tracking: switch tracking to what you are killing.
- Buy the new ranks: on client 1.60.1.71309 the top ranks are the strongest. **Aspect of the Hawk** rank 6 gives +110 ranged attack power (rank 5 +90; rank 7's +120 comes from a class book, not in Forever on the evidence there is), **Hunter's Mark** rank 4 +90 (rank 3 +60) and **Trueshot Aura** rank 5 +90 (rank 4 +65). Cast the highest rank you know; the fight lab does.
- **Auto Shot** keeps firing while you cast **Aimed Shot**, but after you step back it waits until you have stood still for half a second (Blizzard's 16 Oct notes), so don't shuffle between shots.

**When to change it**

- When the mob is nearly dead, stop spending mana: **Auto Shot** and the pet finish it, and you start the next pull fuller.
- If the pet dies mid-fight, finish the mob with **Raptor Strike** and **Wing Clip** (or **Feign Death** if it is going badly), and revive the pet before the next pull.

## Talents while leveling

One point per level from 10, in this order:

| Levels | Talent | Points |
|---|---|---|
| 10-14 | Deadly Aspects (Beast Mastery) | 5 |
| 15-16 | Focused Fire (Beast Mastery) | 2 |
| 17-19 | Endurance Training (Beast Mastery) (tier point: needed to reach Bestial Swiftness) | 3 |
| 20-24 | Unleashed Fury (Beast Mastery) | 5 |
| 25-29 | Ferocity (Beast Mastery) | 5 |
| 30-31 | Bestial Discipline (Beast Mastery) | 2 |
| 32 | Spirit Bond (Beast Mastery) | 1 |
| 33 | Bestial Swiftness (Beast Mastery) (needed for Intimidation) | 1 |
| 34 | Intimidation (Beast Mastery) | 1 |
| 35-39 | Frenzy (Beast Mastery) | 5 |
| 40 | Bestial Wrath (Beast Mastery) | 1 |
| 41-45 | Lethal Attacks (Marksmanship) | 5 |
| 46-50 | Efficiency (Marksmanship) | 5 |
| 51-53 | Improved Stings (Marksmanship) | 3 |
| 54-55 | Careful Aim (Marksmanship) | 2 |
| 56 | Trueshot Aura (Marksmanship) | 1 |
| 57-58 | Improved Tracking (Survival) | 2 |
| 59 | Spirit Bond (Beast Mastery) | 1 |
| 60 | Rapid Killing (Marksmanship) | 1 |

A talent marked as a tier point does nothing in the fight lab's leveling fights; it is in the build because no legal talent that helps can take that point.

## The numbers

| Level | Seconds per kill (same-level mobs, eating and drinking included) | In good Forever gear |
|---|---|---|
| 20 | 16 | 13 |
| 30 | 20 | 17 |
| 40 | 23 | 20 |
| 50 | 24 | 21 |
| 60 | 25 | 22 |

**In good Forever gear**: the same build in the best greens and blues Forever's own item list offers at each level (its random-suffix greens such as "of Frozen Wrath" included, which the fight lab's standard Classic-style gear leaves out), raced the same way (`characters/forever_race.py`, 3,000 fights x 2 seeds, levels 20-60) and scaled to this page's numbers. How much faster depends on the spec: compare the two columns. A "-" marks a build that race has not run (it ran on 2026-11-13, on that day's fight lab; a pick made since has no row yet). The ranking stays on the standard gear, the same gear for every spec; real gear sits in between.

## Other builds of this spec

- [Beast Mastery](../research/leveling/builds/bm-solo-farm.md) (31/20/0, 24 s per kill, level-weighted) — [open the talent tree](https://talentsforever.com/hunter/60/5520001505101051-00505500005--12)
- [Beast Mastery — Leveling (30/21/0)](../research/leveling/builds/beast-mastery-leveling.md) (30/21/0, 23 s per kill, level-weighted) — [open the talent tree](https://talentsforever.com/hunter/60/532002050510025-005355200001--12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427). Simulations, not in-game measurements. Between fights, your own health and mana regeneration keeps running while you eat and drink, as on Classic's servers; not yet checked against a Forever combat log. Do not hand-edit.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

