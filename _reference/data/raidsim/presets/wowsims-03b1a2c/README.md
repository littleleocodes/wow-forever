# Files of the official wowsims/forever at our pin 03b1a2c1e that later upstream commits delete

Vendored byte for byte on 2026-12-03 (re-pin prep): upstream's head 9fdf463ea removes them (Balance's and the feral rotations
moved to `defaults.siml` / `.apl.siml`), and specs.json and play_check.py name them. The paths below this folder are upstream's.

- `ui/specs/druid/balance/apls/default.apl.json`: Balance's base rotation (specs.json `apl`, a fallback: the entry runs our own
  rotations) and its play-check yardstick at the pin. At the re-pin the yardstick becomes the head's converted `defaults.siml` rotation.
- `ui/specs/druid/feralbear/gear_sets/default.gear.json`: the bear entry's standard set.

A repointed path changes no race fingerprint: run.cfg_fingerprint and run.play_fingerprint hash a file's content, not its path.
