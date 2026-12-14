"""No local path in an add-on data file (2026-12-11, the Addons session's privacy scan through the Delegator: the user gives GearCheck
to friends, so a file the add-on ships must not carry a drive letter, a Users folder or a home-folder path). The tools that write
add-on data (addon_values.py, addon_levels.py, addon_guide.py, rest_cues.py) call `check` before writing and refuse to write a file
that fails; `python addon_privacy.py [files]` counts the hits in written files (default: every file of characters/addon/)."""
import json
import pathlib
import re
import sys

HOME = str(pathlib.Path.home())
LOCAL = re.compile(r"(?<![A-Za-z])[A-Za-z]:[\/](?![\/])|[\/]Users[\/]|(?<![\w.])~[\/]|/home/" + "|" + re.escape(HOME).replace(r"\\", r"[\/]"),
                   re.I)


def hits(obj, path=""):
    """Every string (key or value) of a JSON-like object that holds a local path: [(where, string)]."""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str) and LOCAL.search(k):
                out.append((f"{path}/<key>", k))
            out += hits(v, f"{path}/{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            out += hits(v, f"{path}[{i}]")
    elif isinstance(obj, str) and LOCAL.search(obj):
        out.append((path, obj))
    return out


def check(obj, name):
    """Refuse (SystemExit) to write an add-on file holding a local path."""
    h = hits(obj)
    if h:
        raise SystemExit(f"refusing to write {name}: {len(h)} local path(s), e.g. {h[0][0]} = {h[0][1][:120]!r} (addon_privacy.py)")


def rel(path, root):
    """A path inside the repository, written relative to it with forward slashes (anything else is returned as is). A relative path is
    the repository's own (the records write "_reference/data/..."): it is resolved against `root`, never against the working folder
    (2026-12-14: addon_values run from _reference/data doubled every set path, "_reference/data/_reference/data/...", and 8 of 10 heal
    points silently lost their output fields; the Delegator: "a doubled path must never silently empty the fields again")."""
    p = pathlib.Path(str(path))
    r = pathlib.Path(root).resolve()
    if not p.is_absolute():
        p = r / p
    try:
        out = p.resolve().relative_to(r).as_posix()
    except ValueError:
        return str(path).replace("\\", "/")
    parts = out.split("/")
    if any(parts[i:i + 2] == ["_reference", "data"] for i in range(1, len(parts) - 1)):
        raise SystemExit(f"addon_privacy.rel: a doubled repository path {out!r} (from {path!r})")
    return out


if __name__ == "__main__":
    files = [pathlib.Path(f) for f in sys.argv[1:]] or sorted((pathlib.Path(__file__).parent / "addon").glob("forever-*.json"))
    for f in files:
        print(f"{f.name}: {len(hits(json.load(open(f, encoding='utf-8'))))} local path(s)")
