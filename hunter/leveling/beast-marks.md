# Beast-Marks Hunter — Leveling (solo)

[Hunter](../README.md) > [Leveling (solo)](README.md) > Beast-Marks

> **2026-12-10:** Blizzard's hotfixes of 2026-12-08 and 2026-12-09 cut pets' auto attack damage by 17%; logs show it at level 60; no log of a pet below 60 has been published, so that it applies while leveling is taken from the notes, not measured.

*Marksmanship's shot talents first (Lethal Attacks, Efficiency, Careful Aim, Trueshot Aura), then Beast Mastery's pet talents (Unleashed Fury, Ferocity, Spirit Bond).* (a hybrid: Beast Mastery/Marksmanship).

**Leveling from level 1?** [The rotation level by level](beast-marks-by-level.md): what to press as each spell and talent arrives. [Your keys and macros](keybinds.md).

**[Beast-Marks — Leveling](../research/leveling/builds/beast-marks-open-leveling.md)** (23/23/5) — [open the talent tree](https://talentsforever.com/hunter/60/52201005050102-005355200111-5-12)

**Points the fight lab measures at nothing:** **Endurance Training** (2) and **Improved Revive Pet** (1) only count toward the points the tree needs before **Unleashed Fury**; **Rapid Recuperation** (1) does nothing here, and no more useful legal talent was found for its point.

> 🔬 Derived build: found by this project's open leveling search (every legal build, no tree rule, in the fight lab, this project's leveling simulator; the winner picked by a race at levels 20-60). A model of the beta, to check at launch.

**Signature spells:** 98% of the damage at level 60 in the fight lab comes from the spec's core spells (your pet, Auto Shot, Aimed Shot, Barrage, Serpent Sting; this build never casts Arcane Shot, Multi-Shot, Sniper Shot). The spec's rule: at least 70%; **Aimed Shot** cast at level 60.

## How to play

**Before the fight:** Pet out (a cat), **Aspect of the Hawk** up. Send the pet in first and let it hold the mob.

**In the fight**, top to bottom:

1. **Hunter's Mark** while the mob has more than 30% of its health, **Serpent Sting** while it has more than 40%.
2. **Aimed Shot** whenever it is ready while the mob has more than 35% of its health.
3. No other shots on a single mob: the fight lab levels faster skipping **Arcane Shot** and **Multi-Shot** and keeping the mana.
4. **Auto Shot** does the rest. Keep your distance: the bow cannot fire within 8 yards. **Mend Pet** when the pet drops below a third of its health.
5. If a mob reaches you: **Feign Death** to send it back to the pet; when that is on cooldown, **Mongoose Bite** after a dodge, **Raptor Strike** and **Wing Clip** until the pet takes it back.

**Between fights:** Mend the pet below half its health, drink below 15% of your mana, eat below 65% of your health. Whenever you sit down to drink, also eat if your health is not full, and whenever you sit down to eat, also drink if your mana is not full: no extra time (the tuned rules do it). Stand up once the bar you sat down for is full.

## Why this rotation

Beast-Marks levels like Beast Mastery without its two cooldowns: the cat tanks and you shoot from range. The split takes Marksmanship first (levels 10-30 and 32: **Lethal Attacks**, **Efficiency**, **Improved Stings**, **Careful Aim**, **Trueshot Aura**, **Rapid Killing** and **Rapid Recuperation**), **Improved Tracking** at 31, 33-35 and 60, and the pet talents (36-59: **Deadly Aspects**, **Focused Fire**, **Unleashed Fury**, **Ferocity**, **Bestial Discipline**).

**Why it works**

- Send the pet first, then **Hunter's Mark** and **Serpent Sting** while the mob is still healthy (the fight lab: above 30% and 40% of its health). The cat holds the mob until your threat passes 130% of its own. In the fight lab's removal runs at 60 (seconds a kill costs without the talent), **Unleashed Fury** (46-50) is worth about 1.0 second, **Efficiency** (15-19) 0.75 and **Ferocity** (51-55) 0.7: the build's most valuable talents, ahead of **Improved Stings** (20-22) and **Lethal Attacks** (10-14), about 0.5 each.
- **Aimed Shot** (from level 20) is your only cooldown shot on a single mob, cast while the mob has more than 35% of its health: below that, **Auto Shot** and the pet finish the mob, which the tuned rules (2026-11-15) measured slightly faster. The rules never cast **Multi-Shot** (it shares the cooldown) or **Arcane Shot**: their mana is worth more as fewer drinks between pulls. This build has no **Summon Hawk** point anyway.
- **Rapid Fire** at the start of a fight when it is ready: **Rapid Killing** (27 and 29) cuts its cooldown from 5 minutes to 3 and opens **Rapid Recuperation** (30, one point). After **Serpent Sting**, that lets a quarter of your mana regeneration continue while casting for 15 seconds (half after you spend a **Rapid Killing**). Until **Bestial Discipline** (57, one point), which gives the quarter all the time, it is the build's mana in a fight; at 60 the two overlap, and the removal runs measure **Rapid Recuperation** at nothing and **Bestial Discipline** at about 0.2 seconds.
- **Auto Shot** with **Aimed Shot** and the sting is most of your own damage, the cat the rest, and **Auto Shot** cannot fire within 8 yards: step back out if the mob ends up beside you. **Mend Pet** when the pet drops below about a third.
- **Trueshot Aura** (level 25) is a buff you cast in Forever: keep it on.

**Caveats**

- This build does not take **Bestial Wrath**, nor **Intimidation**, so the list leaves out the step that names them, and **Rapid Fire** with it: still press **Rapid Fire** at the start of a fight when it is ready.
- **Endurance Training** (43-44), **Improved Revive Pet** (45) and **Spirit Bond** (59) measured nothing at 60 in the fight lab, where the pet rarely dies. The leveling filler passes moved the other points that measured nothing into **Mortal Shots** (58), **Improved Tracking** (31 and 60) and **Bestial Discipline**'s second point (56, Bestial Swiftness until 2026-11-22). **Rapid Killing** measured almost nothing: its shot bonus after a kill is not in the fight lab.
- **Improved Tracking** (levels 33-35, 3 points) adds 1% a point, and only against the creature type you are tracking: switch tracking to what you are killing.
- The lab drinks below 15% of your mana (the tuned rules of 2026-11-15: fewer stops measured slightly faster) and eats below 65% of your health. Whenever you sit down to drink or eat, do both while the other bar is not full: it costs no extra time (the tuned rules of 2026-11-17). A mob that turns on you: **Feign Death** sends it back to the pet; while it is on cooldown, **Mongoose Bite**, **Raptor Strike** and **Wing Clip** hold it until the pet's Growl takes it back.
- Buy the new ranks: on client 1.60.1.71309 the top ranks are the strongest. **Aspect of the Hawk** rank 6 gives +110 ranged attack power (rank 5 +90; rank 7's +120 comes from a class book, not in Forever on the evidence there is), **Hunter's Mark** rank 4 +90 (rank 3 +60) and **Trueshot Aura** rank 5 +90 (rank 4 +65). Cast the highest rank you know; the fight lab does.
- **Auto Shot** keeps firing while you cast **Aimed Shot**, but after you step back it waits until you have stood still for half a second (Blizzard's 16 Oct notes), so don't shuffle between shots.

**When to change it**

- Several mobs: **Multi-Shot** and **Volley** (no cooldown in Forever) instead of single-target shots.
- If the pet dies, finish the mob in melee or **Feign Death**, and revive it before the next pull. When a mob is nearly dead, stop spending mana and let **Auto Shot** and the pet finish it.

## Talents while leveling

One point per level from 10, in this order:

| Levels | Talent | Points |
|---|---|---|
| 10-14 | Lethal Attacks (Marksmanship) | 5 |
| 15-19 | Efficiency (Marksmanship) | 5 |
| 20-22 | Improved Stings (Marksmanship) | 3 |
| 23-24 | Careful Aim (Marksmanship) | 2 |
| 25 | Trueshot Aura (Marksmanship) | 1 |
| 26 | Careful Aim (Marksmanship) | 1 |
| 27 | Rapid Killing (Marksmanship) | 1 |
| 28 | Careful Aim (Marksmanship) | 1 |
| 29 | Rapid Killing (Marksmanship) | 1 |
| 30 | Rapid Recuperation (Marksmanship) (no effect in the fight lab; the talent order needs a point here) | 1 |
| 31 | Improved Tracking (Survival) | 1 |
| 32 | Careful Aim (Marksmanship) | 1 |
| 33-35 | Improved Tracking (Survival) | 3 |
| 36-40 | Deadly Aspects (Beast Mastery) | 5 |
| 41-42 | Focused Fire (Beast Mastery) | 2 |
| 43-44 | Endurance Training (Beast Mastery) (tier point: needed to reach Unleashed Fury) | 2 |
| 45 | Improved Revive Pet (Beast Mastery) (tier point: needed to reach Unleashed Fury) | 1 |
| 46-50 | Unleashed Fury (Beast Mastery) | 5 |
| 51-55 | Ferocity (Beast Mastery) | 5 |
| 56-57 | Bestial Discipline (Beast Mastery) | 2 |
| 58 | Mortal Shots (Marksmanship) | 1 |
| 59 | Spirit Bond (Beast Mastery) | 1 |
| 60 | Improved Tracking (Survival) | 1 |

A talent marked as a tier point does nothing in the fight lab's leveling fights; it is in the build because no legal talent that helps can take that point.

## The numbers

| Level | Seconds per kill (same-level mobs, eating and drinking included) | In good Forever gear |
|---|---|---|
| 20 | 16 | 13 |
| 30 | 19 | 16 |
| 40 | 23 | 21 |
| 50 | 24 | 21 |
| 60 | 25 | 21 |

**In good Forever gear**: the same build in the best greens and blues Forever's own item list offers at each level (its random-suffix greens such as "of Frozen Wrath" included, which the fight lab's standard Classic-style gear leaves out), raced the same way (`characters/forever_race.py`, 3,000 fights x 2 seeds, levels 20-60) and scaled to this page's numbers. How much faster depends on the spec: compare the two columns. A "-" marks a build that race has not run (it ran on 2026-11-13, on that day's fight lab; a pick made since has no row yet). The ranking stays on the standard gear, the same gear for every spec; real gear sits in between.

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427). Simulations, not in-game measurements. Between fights, your own health and mana regeneration keeps running while you eat and drink, as on Classic's servers; not yet checked against a Forever combat log. Do not hand-edit.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

