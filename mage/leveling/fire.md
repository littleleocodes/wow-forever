# Fire Mage — Leveling (solo)

[Mage](../README.md) > [Leveling (solo)](README.md) > Fire

**Leveling from level 1?** [The rotation level by level](fire-by-level.md): what to press as each spell and talent arrives. [Your keys and macros](keybinds.md).

**[Fire — Leveling (1/32/18, open talent search)](../research/leveling/builds/fire-open-leveling.md)** (1/32/18) — [open the talent tree](https://talentsforever.com/mage/60/1-55500301200133031-2035020201003-12)

> 🔬 Derived build: found by this project's open leveling search (every legal build, no tree rule, in the fight lab, this project's leveling simulator; the winner picked by a race at levels 20-60). A model of the beta, to check at launch.

**Signature spells:** 71% of the damage at level 60 in the fight lab comes from the spec's core spells (Fireball, Pyroblast, Fire Blast, Ignite; this build never casts Scorch, Flamestrike). The spec's rule: at least 60%; **Fireball**, **Pyroblast** cast at level 60.

## How to play

**Before the fight:** **Frost Armor** (**Ice Armor** from level 30, **Mage Armor** from 34) and **Arcane Intellect** up; **Combustion** at the pull when it is ready (once you have the talent, at 40). Pull from as far away as you can.

**In the fight**, top to bottom:

1. From level 20 (the **Pyroblast** talent), open every pull with a hard-cast **Pyroblast**; before that, and after it, **Fireball** while the mob walks in and whenever nothing below applies, while the mob has more than about a third (35%) of its health and you have more than 15% of your mana.
2. **Fire Blast** when the mob would reach you before a **Fireball** lands, once it is on you, or when it will kill. No Scorch: the tuned rules never cast it.
3. **Frost Nova** when it reaches you, then step back; Blast Wave, in a build that takes it, if **Frost Nova** is on cooldown and the mob has more than about a third of its health.
4. **Ice Lance** while the mob is frozen (from level 52); **Pyroblast** again at 3 stacks of **Heating Up** (from level 25), while the mob has more than 35% of its health.
5. Below about a third of the mob's health, or under 15% of your mana, no **Fireball**: finish with **Fire Blast**, an **Ice Lance** or your wand.
6. **Counterspell** a mob that casts spells.

**Between fights:** Drink your conjured water below 15% of your mana and eat below 80% of your health (the tuned rules of 2026-11-20), **Evocation** in place of a drink when it is ready and you are under 15% mana. Whenever you sit down to drink, also eat if your health is not full, and whenever you sit down to eat, also drink if your mana is not full: no extra time (the tuned rules do it). Stand up once the bar you sat down for is full. **Evocation** is not a sit and brings no food.

## Why this rotation

Fire levels with **Fireball** at range and **Fire Blast** up close, opens every pull from level 20 with a hard-cast **Pyroblast**, and borrows the Frost tree's freeze: **Frost Nova**, a step back, and **Ice Lance** into the frozen mob; **Heating Up** (level 25) brings a second **Pyroblast** at 3 stacks. The page's order is **Accelerant** and **Ignite** to 19, **Pyroblast** at 20, then the Fire tree from 21 to 41 (**Improved Fire Blast**, **Burning Soul**, **Heating Up** at 25, **Master of Elements**, **Critical Mass**, **Incineration**, **Fire Power**, **Combustion** at 40), then 18 Frost points and one Arcane point from 42 to 60 (**Ice Lance** at 52, **Shatter** by 59, **Wand Specialization** at 60): the open search's own-tree-first order, 1.5% / 1.3% faster per kill at levels 20-60 on two seeds than the order with the Frost points first (5% faster at 30, 8% at 40, 6% slower at 50; 2026-11-23). In the 20-60 race of 2026-12-04 (client 1.60.1.71139) it takes about 32.7 seconds per kill level-weighted, the slowest of the mage leveling pages, about 25% behind the Arcane page's build (26.2). The page's numbers table has each level.

**Why it works**

- The 18 Frost points: **Precision** (hit), **Frost Warding**, **Improved Frost Nova** (**Frost Nova** back 4 seconds sooner), **Ice Shards**, **Ice Lance**, **Frost Channeling** (Frost spells 10% cheaper) and **Shatter**; since the open search of 2026-11-17 no Frostbite, so only **Frost Nova** freezes the mob. A frozen mob takes 300% more damage from **Ice Lance**, which crits 50% more often there with **Shatter** and for double with **Ice Shards**; **Ice Lance** has an 8-second cooldown, one per freeze, and shares it with **Fire Blast**. In the open search of 2026-11-20, taking out **Shatter** costs about 3.1 seconds per kill at 60 and **Ice Lance** 2.2.
- **Fireball** from as far away as you can, and as the filler whenever nothing else applies, while the mob has more than about a third (35%) of its health and you have more than 15% of your mana. Below that health the tuned rules (2026-11-15) start no **Fireball** or **Pyroblast**: a long cast overkills. Under 15% mana they start no **Fireball** either: **Fire Blast** and the wand end the fight, and you drink after it (the drink rule is 15% too). **Accelerant** takes half a second off its cast at 5 points.
- **Pyroblast** opens every pull (a tuned rule that makes the Fire signature spell part of every fight): a 6-second cast the mob runs in during, so finish it and go on. After that it goes out again only at 3 stacks of **Heating Up**, while the mob has more than a third of its health. The tune of 2026-11-20 had also hard-cast it whenever its whole cast would end before the mob could hit you (into a **Frost Nova** freeze, with one or two stacks); the re-tune of 2026-12-04 dropped that rule, about 0.5% faster per kill on two seeds.
- **Fire Blast** is your instant: when the mob would reach you before a **Fireball** lands, when it is on you and **Frost Nova** is down, to finish a mob it will kill, and whenever it is ready once the rules start no **Fireball** (the mob's last third, or under 15% of your mana). **Improved Fire Blast** takes 1 second off its 8-second cooldown at 21 and 2 from 22, **Critical Mass** and **Incineration** (10% on **Fire Blast** and **Ice Lance** at 5 points) add crit, and every hit adds a **Heating Up** stack. A **Fire Blast** puts **Ice Lance** on cooldown too, and the other way round.
- **Heating Up**: crits with **Fireball**, **Fire Blast** and **Scorch**, and every **Fire Blast** hit, each cut your next **Pyroblast**'s cast by 25%, up to 3 stacks. At 3 stacks its 6-second cast takes 1.5 seconds. On one mob the 3 stacks rarely come together before it dies; one or two already let a **Pyroblast** fit into a freeze, and the opener stays the main one.
- **Frost Nova** when the mob reaches you with more than about a tenth of its health left, at any mana: the rules of 2026-11-15 dropped the old floor of 30% of your mana. Then step back; **Ice Lance** while it is frozen; with **Frost Nova** down, **Fire Blast** and keep casting. The tuned rules never cast **Scorch**.
- **Ignite** (40% of every crit's damage over 4 seconds), **Master of Elements** (30% of the base cost back on every Fire or Frost crit) and **Fire Power** (up to 12% more Fire damage with several Fire effects on the mob) are the Fire tree's passive half. **Combustion** goes at the pull once you have it at level 40.

**Caveats**

- This build has no Ice Block: a pull that goes wrong is **Blink**, **Mana Shield** or a healing potion.
- Mana: **Fireball** costs 410 at top rank against 290 for a **Frostbolt**. Drink below 15% of your mana and eat below 80% of your health (the tuned rules; 80% since 2026-11-20); use **Evocation** between fights in place of a drink, when it is ready and you are under 15% mana. Whenever you sit down to drink or eat, do both while the other bar is not full: it costs no extra time (the tuned rules of 2026-11-17).
- Armor: **Mage Armor** from 34, as on the other mage leveling pages: the tune of 2026-11-17, once you eat while you drink, found it about 1.2% faster per kill. The rules of 2026-11-15 had kept **Ice Armor** to 60 (Mage Armor was no faster then).
- Pulls of several mobs: **Flamestrike** hits them all, but the fight lab only measured single pulls for Fire.
- This is the open leveling search's 1/32/18 winner of 2026-11-20, 0.7% faster per kill at levels 20-60 than the build it replaced. The leveling filler pass of the same day moved two points that measured nothing or only held a tier open, Improved Scorch and Improved Fire Ward, to **Burning Soul** (26 since the order of 2026-11-23) and **Improved Fire Blast** (22); **Precision**'s third point measured nothing too, and stays because it holds **Ice Shards**' row open.

**When to change it**

- On a nearly dead mob (below about a third), finish with an instant that will kill (**Fire Blast**, an **Ice Lance** into a freeze) or the wand rather than start a **Fireball**.

## Talents while leveling

One point per level from 10, in this order:

| Levels | Talent | Points |
|---|---|---|
| 10-14 | Accelerant (Fire) | 5 |
| 15-19 | Ignite (Fire) | 5 |
| 20 | Pyroblast (Fire) | 1 |
| 21-22 | Improved Fire Blast (Fire) | 2 |
| 23-24 | Burning Soul (Fire) | 2 |
| 25 | Heating Up (Fire) | 1 |
| 26 | Burning Soul (Fire) | 1 |
| 27-29 | Master of Elements (Fire) | 3 |
| 30-32 | Critical Mass (Fire) | 3 |
| 33-34 | Incineration (Fire) | 2 |
| 35-37 | Fire Power (Fire) | 3 |
| 38-39 | Incineration (Fire) | 2 |
| 40 | Combustion (Fire) | 1 |
| 41 | Incineration (Fire) | 1 |
| 42-43 | Precision (Frost) | 2 |
| 44-45 | Frost Warding (Frost) | 2 |
| 46 | Precision (Frost) | 1 |
| 47-48 | Improved Frost Nova (Frost) | 2 |
| 49-51 | Ice Shards (Frost) | 3 |
| 52 | Ice Lance (Frost) | 1 |
| 53-54 | Frost Channeling (Frost) | 2 |
| 55-56 | Ice Shards (Frost) | 2 |
| 57-59 | Shatter (Frost) | 3 |
| 60 | Wand Specialization (Arcane) | 1 |

## The numbers

| Level | Seconds per kill (same-level mobs, eating and drinking included) |
|---|---|
| 20 | 31 |
| 30 | 34 |
| 40 | 35 |
| 50 | 33 |
| 60 | 29 |

## Other builds of this spec

- [Fire — Leveling (1/32/18, derived)](../research/leveling/builds/fire-leveling.md) (1/32/18, 33 s per kill, level-weighted) — [open the talent tree](https://talentsforever.com/mage/60/1-55500201210133031-2034320001003-12)
- [Fire (optimized)](../research/leveling/builds/opt-fire-leveling-leveling-st.md) (4/31/16, 34 s per kill, level-weighted) — [open the talent tree](https://talentsforever.com/mage/60/202-05523301210103131-203030330101-12)

---
*Generated by `_reference/data/render_modes.py` on 2026-12-17 from this project's builds and simulations of the WoW: Forever beta (talent data: client build 1.60.1.71309; spell numbers: client 1.60.1.71427). Simulations, not in-game measurements. Between fights, your own health and mana regeneration keeps running while you eat and drink, as on Classic's servers; not yet checked against a Forever combat log. Do not hand-edit.*

*The spell text these pages quote is on 1.60.1.71427 and the talent text on 1.60.1.71309; the live client is 1.60.1.71427 (2026-12-14).*

