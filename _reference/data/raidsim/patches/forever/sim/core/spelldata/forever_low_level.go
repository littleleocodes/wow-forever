package spelldata

import (
	"strconv"
	"sync"

	"github.com/wowsims/forever/sim/core"
)

// wow-forever patch (2026-12-03, re-pin prep): the table behind core.ForeverLowLevelFactor (patches/forever/sim/core/forever_low_level.go).
// A row is in it when it is a ranked class spell (a class family, "Rank N"), has a SpellLevels row, is taught below 20, and another rank
// of the same spell (same family and name) is taught at 20 or above. Built on first use: the rows are installed by this package's own
// initializers, whose order against this file's is not fixed.
var (
	lowLevelOnce  sync.Once
	lowLevelTable map[int32]float64
)

func init() {
	core.ForeverLowLevelFactor = lowLevelFactor
}

func lowLevelFactor(id int32) float64 {
	lowLevelOnce.Do(buildLowLevel)
	if f, ok := lowLevelTable[id]; ok {
		return f
	}
	return 1
}

func buildLowLevel() {
	table := map[int32]float64{}
	key := func(s *Spell) string { return strconv.Itoa(int(s.ClassFlags.Family)) + "|" + s.Name }
	ranked := func(s *Spell) bool { return s.ClassFlags.Family != 0 && !s.NoSpellLevels && s.Rank != "" && s.SpellLevel > 0 }
	top := map[string]int16{}
	for _, s := range All() {
		if ranked(s) && s.SpellLevel > top[key(s)] {
			top[key(s)] = s.SpellLevel
		}
	}
	for _, s := range All() {
		if !ranked(s) || s.SpellLevel >= 20 || top[key(s)] < 20 {
			continue
		}
		table[s.ID] = max(0, 1-float64(20-s.SpellLevel)*0.0375)
	}
	lowLevelTable = table
}
