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
    """A path inside the repository, written relative to it with forward slashes (anything else is returned as is)."""
    p = pathlib.Path(str(path))
    try:
        return p.resolve().relative_to(pathlib.Path(root).resolve()).as_posix()
    except ValueError:
        return str(path).replace("\\", "/")


if __name__ == "__main__":
    files = [pathlib.Path(f) for f in sys.argv[1:]] or sorted((pathlib.Path(__file__).parent / "addon").glob("forever-*.json"))
    for f in files:
        print(f"{f.name}: {len(hits(json.load(open(f, encoding='utf-8'))))} local path(s)")
