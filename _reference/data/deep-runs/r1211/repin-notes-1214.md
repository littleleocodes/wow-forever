# Re-pin notes, 9774cb963 -> 3e9640d89 (2026-12-14, read only; for the Delegator's re-pin assessment after the E-lite stop)

Read from tree diffs pin -> head in the simulator clone (shallow at the pin; 38 first-parent commits: 37 PR merges + 1f0922b1ce).
Checked by hand: 38 first-parent commits; EnemyAutoAttackAPCoefficient 0.00052 -> 0.00102 (sim/core/constants.go); Seal of Fury's
judgement line now `judgementDamage.Roll(sim)+spellPower` (our patch anchor `Average()` no longer matches).

## Items
- Weapon proc rates (tools/database/overrides/weapon_procs.go -> db.json procRate): Destiny 647 1.05 -> 1.0; Hand of Edward 2243 1.15 -> 1.0;
  Deathbringer 17068 1 -> 2; Vis'kag 17075 0.6 -> 0.95; Volcanic Hammer 12792 1 -> 0.5; Eskhandar's Left Claw 18202 1 -> 2.1, Right Claw
  18203 1 -> 1.5; Abysswalker Greathammer 280206 1.7 -> 1.5; Nightblade, Hedgecutter, Treant's Bane, Blight, Grim Reaper, Masterwork
  Stormhammer, ~15 small 0.05-0.25 moves. New rates: Windreaper 15853 2, Quel'Serrar 18348 Sanctuary 2 (+13 Defense), Hexcalibur 278661 2,
  Wyr'raendor 278217 2, Yjn'raathma 278224 2.05, Secare'alas 278461 3.1, Amalgamation Splitter 280207 2.1 (x3 from the front). New
  hand-coded procs: Prism of Duality 278304 2.8 PPM (was in missing_effects), Soulrip Staff 278229 2.1.
- Molten Core: no item leaves db.json; the drop sources of 11 items and the 10 bosses leave. Earthshaker, Eye of Divinity, Choker of the
  Fire Lord, Essence of the Pure Flame, Talisman of Ephemeral Power, Quick Strike Ring, Heavy Dark Iron Ring, Band of Sulfuras, Cauterizing
  Band, Ring of Spell Power: sourceless, phase 2 (our pool: later_phase -> out of every tier). Eskhandar's Right Claw -> Hyjal (Sylvestris
  Dusksong), phase 1; Left Claw + Hyjal; Pelt + Barrow Deeps. Enchants 2504/2505 lose the Molten Core source.
- Phase rule: 21 items phase 2 -> 1 (Thaloruun, Shackles of Lost Sisters, Vambraces of Echoing Stone, Black Court Bindings, Leggings of
  Overwhelming Power, Eskhandar's Right Claw, Sun Shades ...); 217 items gain raid sources (Hyjal 162, Barrow Deeps 54, Onyxia 1); enchant
  2504 phase 1 (Barrow Deeps, Hyjal); Dust to Dust (96422) formulas 7659/7660/7663/7664 phase 1.
- 71346 items: one new item (Bracers of the Unmade King 280208); no base stat changes; area bonuses (Moonwoven night, Dawnbloom day,
  Stillwater water); six Zul'Gurub consumables removed (#1533).

## Sim code
- #1423: base and spell power roll apart (Roll, BonusVariance/WholeHitVariance); pets, warlock pets and item procs roll; one level-share rule
  for proc chance, Oath of Light, priest heal coefficients.
- #1513: the default target's swing coefficient 0.00052 -> 0.00102: every tank number moves (the boss's raw swing about +11%).
- #1546 shield spikes unavoidable, never crit. #1283/#1545 lazy regen, auras expire on time. #1550 lower Frostbolt ranks' Winter's Chill
  by cast time. #1505 Natural flasks only in Hyjal/Barrow Deeps zones (no entry of ours uses one; the Arms preset adds Flask of Natural
  Aggression).
- Hotfix 114997 spell data: Power Word: Shield 1-9, Ice Barrier 1-3, Mana Shield 1-5, Fire/Frost Ward 1-4, Drain Life 1-5 stronger;
  elixirs 60 min.
- Protos additive only (AreaType, Encounter time_of_day/season/in_water, Target.creature_melee_damage_mod, Hunter NormalWeave,
  VersusSchoolDamage).
- Our patches: 14 of 15 edits.json anchors match at head; Seal of Fury's does not (rewrite before a re-pin).

## Presets and rotations
- Arms: arms.apl drops the "no Improved Slam" guard on the 90-rage Heroic Strike; preset talents 30303213132215201-55050000002-2 ->
  30303213132215201-05050005012-1 (Enrage, Reckless Swings; upstream: +1.26% single target); Flask of Natural Aggression. No warrior sim code.
- Hunter: turret (Summon Hawk sequence, Multi-Shot rule), turret_hawk (now `use turret.apl.siml with $use_summon_hawk`), default,
  normal_weave changed. New BiS presets: hunter bis_melee/bis_turret/bis_weave, mage raidArcane/raidFire/raidFrost. Holy paladin testing
  build. Presets start in Hyjal Summit.

## Our files
- Tier sets with a substantive change: Easy 0/39; True Pre-BiS 4/41 (Destiny: paladin Ret, prot-ret hybrid, warrior Arms, Fury 2H);
  True BiS 23/39 (36/39 with source-only gains): Prism of Duality 6 (mage Frost, Arcane-Frost, paladin Ret, holy-ret and prot-ret
  hybrids, druid feral tank), Abysswalker Greathammer 3, Deathbringer 2 (hunter Survival, BM-SV), Eskhandar's Left Claw 1, Destiny 1
  (Arms), phase-1 moves (Shackles 4 healer sets, Vambraces 4, Black Court Bindings 3, Leggings 3), area items (Eskhandar's Pelt 5,
  Collar 1, Moonwoven 2, Stillwater 1). -nopvp 25/62 (Hand of Edward in shaman-elemental-prebis-nopvp), -rank 18/62, -raid 1/2.
- Standard p1opt sets: 14/16 hold Molten Core items; 5 hold enchant 2504.
- specs.json: hunter mm-raid, mm-lonewolf-raid (upstream/turret.apl.json), bm-raid (upstream/turret_hawk.apl.json): converted copies
  upstream changed: play check (e) fails until re-converted. The preset gate records (pg1210) race the old Arms preset.
- Pushes 115009-115028: no class spell change found; 26e158047d (to 115019): tooltip text (Touch of the Grave, Winter's Chill, Tea with
  Sugar, Razorlash Root, Tessa's Tonic, Enchant 1503) and an attribute bit on Welcoming Campfire 1229739 / Camp Benefits 1229741;
  db1d3bc371: no row changed 115026 -> 115028. The data changes are at 114997.

Not determined: sizes (nothing simulated); whether the list maker admits raid items through RAID_OK or its own table; Prism's pin-era number.
