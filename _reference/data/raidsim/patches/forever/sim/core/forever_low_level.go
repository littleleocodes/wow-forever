package core

import "os"

// wow-forever patch (2026-12-03, re-pin prep; the independent audit's D12 guard of 2026-11-20): Classic's rule for spells taught below
// level 20, a rank's spell power coefficient reduced by 3.75% for each level its SpellLevel sits below 20 (rank 1 of a spell taught at 1
// keeps 28.75%). The simulator gives such ranks their full coefficient, and a rank-2 Smite had won 12-14% as a mana tool on that gap.
// Applied to the spell damage of player spells only (BonusDamage's non-physical branch: direct hits and dot ticks; the spell power class
// code adds by hand, through ForeverLowLevel; and the target's flat school bonus, Judgement of the Crusader, in applyTargetModifiers),
// for the ranks of a class spell that also has a rank taught at 20 or above (patches/forever/sim/core/spelldata/forever_low_level.go
// builds the table). The target's bonus: CMaNGOS-Classic passes it through the caster's SpellBonusWithCoeffs, which applies the level
// penalty (Unit::SpellDamageBonusTaken); Blizzard's own rule for it is not established, and the cut is the conservative reading.
// Heals are left alone: upstream prices a priest heal rank's +healing by its MaxLevel (EV-0243, ff8cd157a), and our healer lab carries
// its own downranking rule. Forever's own rule is not documented; this is Classic's, an assumption.
// WOW_FOREVER_LOW_LEVEL_PENALTY=0 turns it off (the simulator's own behavior).
var foreverLowLevelOff = os.Getenv("WOW_FOREVER_LOW_LEVEL_PENALTY") == "0" // read once at program start

// Set by the spelldata package (it imports core, so core cannot import it): the factor for a spell id, 1 for every spell outside the rule.
var ForeverLowLevelFactor func(spellID int32) float64

// ForeverLowLevel is foreverLowLevel for class code that adds spell power by hand instead of through BonusDamage (2026-12-03, the
// Delegator's finding 2B: Holy Strike, Judgement of Fury and Seal of Fury's proc call spell.SpellDamage themselves; edits.json wraps them).
func ForeverLowLevel(spell *Spell) float64 { return foreverLowLevel(spell) }

func foreverLowLevel(spell *Spell) float64 {
	if foreverLowLevelOff || ForeverLowLevelFactor == nil || spell.Unit == nil || spell.Unit.Type != PlayerUnit {
		return 1
	}
	return ForeverLowLevelFactor(spell.ActionID.SpellID)
}
