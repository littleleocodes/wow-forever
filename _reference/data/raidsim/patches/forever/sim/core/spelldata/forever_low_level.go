package spelldata

import (
	"strconv"
	"sync"

	"github.com/wowsims/forever/sim/core"
)

// wow-forever patch (2026-12-03, re-pin prep): the table behind core.ForeverLowLevelFactor (patches/forever/sim/core/forever_low_level.go).
// A rank is a ranked class spell (a class family, "Rank N") with a SpellLevels row. A row's level and spell are its own, unless a rank
// below 20 of the same family references it (RefIDs): then the referencing rank's, since the row belongs to that rank (the damage row of
// a channel, Arcane Missile 7268, named apart from its cast; a seal's proc rows, which carry SpellLevel 1). A row is in the table when
// that level is below 20, another rank of that spell (same family and name) is taught at 20 or above, and no rank taught at 20 or above
// references the row (a row a high rank shares: Judgement of Fury 20232, the top Seal of Fury ranks' procs).
// Revised 2026-12-03 after the Delegator's review (findings 2A and 11): the first rule grouped by the row's own name and level, so
// Arcane Missiles rank 1's damage row kept its full coefficient and the top ranks' Seal of Fury procs were cut to 28.75%.
// Built on first use: the rows are installed by this package's own initializers, whose order against this file's is not fixed.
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
	byID := map[int32]*Spell{}
	for _, s := range All() {
		byID[s.ID] = s
		if ranked(s) && s.SpellLevel > top[key(s)] {
			top[key(s)] = s.SpellLevel
		}
	}
	highRef := map[int32]bool{}
	parent := map[int32]*Spell{} // a referenced ranked row of the same family -> the highest rank below 20 referencing it
	for _, s := range All() {
		if !ranked(s) {
			continue
		}
		for _, r := range s.RefIDs {
			if s.SpellLevel >= 20 {
				highRef[r] = true
				continue
			}
			c := byID[r]
			if c == nil || !ranked(c) || c.ClassFlags.Family != s.ClassFlags.Family {
				continue
			}
			if p := parent[r]; p == nil || s.SpellLevel > p.SpellLevel {
				parent[r] = s
			}
		}
	}
	for _, s := range All() {
		if !ranked(s) || highRef[s.ID] {
			continue
		}
		owner := s
		if p := parent[s.ID]; p != nil {
			owner = p
		}
		if owner.SpellLevel >= 20 || top[key(owner)] < 20 {
			continue
		}
		table[s.ID] = max(0, 1-float64(20-owner.SpellLevel)*0.0375)
	}
	lowLevelTable = table
}
