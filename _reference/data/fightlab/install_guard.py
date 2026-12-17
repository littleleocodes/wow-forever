"""The one door a tool's new rotation rules go through (2026-12-16, the Delegator, after rules_retune.py installed a slower Holy set that
failed the signature audit and the play check): the rules are written only while every row of the rotation passes the signature audit and
the play check has no FAIL it did not have with the saved rules; else the saved file is put back. Both checks run before and after, on a
fresh level_guides measure (the play check reads it, and it is stale once the rules change). Speed is the caller's test."""
import pathlib
import re
import subprocess
import sys

D = pathlib.Path(__file__).resolve().parents[1]


def _run(args):
    r = subprocess.run([sys.executable, "-u"] + args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode == 3221226356:   # Windows heap crash (0xC0000374), seen once in a pool's exit (2026-12-16): one more try
        print(f"install guard: {args[0]} crashed (0xC0000374), running it again", flush=True)
        r = subprocess.run([sys.executable, "-u"] + args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"{args[0]} failed (rc {r.returncode}): {r.stderr[-800:]}")
    return r.stdout


def _checks(cls, rot, jobs):
    """(signature fails of the rotation's rows, play-check fails of its guides), numbers stripped so a moved figure is not a new fail."""
    j = ["--jobs", str(jobs)]
    _run([str(D / "level_guides.py"), cls, "--measure"] + j)
    sig, seen = set(), 0
    for line in _run([str(D / "fightlab" / "signature_audit.py"), cls] + j).splitlines():
        m = re.match(r"\s+(.+?) \[(\w+): (\S+) \S+\] (\S+) \(tuned\): .*; (OK|FAIL.*)$", line)
        if m and m[4] == rot:
            seen += 1
            if m[5] != "OK":
                sig.add(f"{m[1]} {m[2]} {m[3]}")
    play, spec, guides = set(), None, 0
    for line in _run([str(D / "fightlab" / "play_check.py"), cls] + j).splitlines():
        m = re.match(r"== \S+ (.+?) \(\S+, (\S+)\): (pass|FAIL)$", line)
        if m:
            spec = m[1] if m[2] == rot else None
            guides += spec is not None
        elif spec and line.startswith("   FAIL "):
            play.add(f"{spec}: " + re.sub(r"[0-9.+%-]+", "#", line[8:]))
    if not seen or not guides:
        raise RuntimeError(f"install guard: no row of {rot} read ({seen} signature, {guides} play check): nothing installed")
    return sig, play


def install(cls, rot, path, text, jobs):
    """Write `text` to the rules file when it passes; else restore it. Returns the list of reasons it was refused ([] = installed)."""
    path = pathlib.Path(path)
    old = path.read_bytes() if path.exists() else None

    def restore():
        if old is None:
            path.unlink(missing_ok=True)
        else:
            path.write_bytes(old)
    before = _checks(cls, rot, jobs)
    try:
        path.write_text(text, encoding="utf-8", newline="\n")
        sig, play = _checks(cls, rot, jobs)
    except BaseException:
        restore()
        raise
    why = [f"signature audit: {x}" for x in sorted(sig)] + [f"play check, new fail: {x}" for x in sorted(play - before[1])]
    if why:
        print("install guard refused: " + "; ".join(why), flush=True)
        restore()
        _run([str(D / "level_guides.py"), cls, "--measure", "--jobs", str(jobs)])
    return why
