package warlock

import "os"

// wow-forever patch (2026-12-08, the December re-pin): demons' swings leave out Warlock Pet Scaling's -20% auto attack damage, as the
// live game does today. Upstream's EV-0280 (pull request #1477) measured the Sayaad after the 2026-12-08 hotfix at 154.3 a normal swing
// against 153.0 without the cut and 122.4 with it, and gives demons the cut by its owner's ruling that their miss is a bug being fixed.
// WOW_FOREVER_DEMON_SWING_CUT=1 restores upstream's rule (every pet takes it). Flip the default when a push or a log shows the fix live.
var foreverDemonSwingCut = os.Getenv("WOW_FOREVER_DEMON_SWING_CUT") == "1" // read once at program start
