#!/usr/bin/python
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

SCRIPT = "cpis-candidate-caret"
BUS = ("org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus")
SCRIPTING = ("org.kde.KWin", "/Scripting", "org.kde.kwin.Scripting")
KWIN = ("org.kde.KWin", "/KWin", "org.kde.KWin")
PACKAGE = Path(__file__).resolve().parent


def call(endpoint, method, *args):
    result = subprocess.run(
        ["busctl", "--user", "--json=short", "call", *endpoint, method, *args],
        text=True, capture_output=True, check=True, timeout=3,
    )
    if not result.stdout.strip():
        return None
    values = json.loads(result.stdout)["data"]
    return values[0] if values else None


def has_compositor():
    return call(BUS, "NameHasOwner", "s", "org.kde.KWin") is True


def check_abi():
    manifest = json.loads((PACKAGE / "abi.json").read_text())
    owner = call(BUS, "GetConnectionUnixProcessID", "s", "org.kde.KWin")
    support = call(KWIN, "supportInformation")
    # KWin's historical Qt compile version can differ from the Qt it runs with.
    for key in ("KWin version", "Qt Version"):
        observed = re.search(rf"^{re.escape(key)}:\s*(.+)$", support, re.M)
        if not observed or observed[1].strip() != manifest["runtime"][key]:
            raise RuntimeError(f"running {key} differs from the tested build")

    # KWin can still be running the old library after a package replacement.
    stat = Path(f"/proc/{owner}/stat").read_text().rsplit(")", 1)[1].split()
    boot = re.search(r"^btime (\d+)$", Path("/proc/stat").read_text(), re.M)
    if boot is None:
        raise RuntimeError("could not verify compositor start time")
    started = int(boot[1]) + int(stat[19]) / os.sysconf("SC_CLK_TCK")
    for path, expected_digest in manifest["libraries"].items():
        library = Path(path)
        if library.stat().st_ctime > started + 1:
            raise RuntimeError(f"{library.name} was replaced after KWin started")
        with library.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != expected_digest:
            raise RuntimeError(f"{library.name} differs from the tested build")


def unload(runtime):
    try:
        if has_compositor() and call(SCRIPTING, "isScriptLoaded", "s", SCRIPT):
            call(SCRIPTING, "unloadScript", "s", SCRIPT)
            for _ in range(12):
                if not call(SCRIPTING, "isScriptLoaded", "s", SCRIPT):
                    break
                time.sleep(0.1)
            else:
                raise RuntimeError("KWin did not unload the caret script")
    finally:
        for item in ("anchor", "anchor.ready"):
            (runtime / item).unlink(missing_ok=True)


def load(runtime):
    for _ in range(20):
        if has_compositor():
            break
        time.sleep(0.2)
    else:
        raise RuntimeError("KWin was not ready")
    check_abi()
    unload(runtime)

    module = runtime / "probe"
    if module.is_symlink():
        if module.resolve() != PACKAGE / "probe":
            raise RuntimeError("unexpected runtime QML module path")
    else:
        module.symlink_to(PACKAGE / "probe", target_is_directory=True)

    source = (PACKAGE / "monitor.qml").read_text()
    script = runtime / "monitor.qml"
    script.write_text(source.replace("@ANCHOR_FILE@", json.dumps(str(runtime / "anchor"))))
    identifier = call(SCRIPTING, "loadDeclarativeScript", "ss", str(script), SCRIPT)
    if not isinstance(identifier, int) or identifier < 0:
        raise RuntimeError("KWin rejected the caret script")

    try:
        call(("org.kde.KWin", f"/Scripting/Script{identifier}", "org.kde.kwin.Script"), "run")
        ready = runtime / "anchor.ready"
        for _ in range(30):
            if ready.is_file() and ready.read_text() == "ready\n":
                print("KWin caret provider ready", flush=True)
                return
            time.sleep(0.1)
        raise RuntimeError("KWin caret provider did not confirm initialization")
    except (OSError, RuntimeError, subprocess.SubprocessError):
        unload(runtime)
        raise


if __name__ == "__main__":
    action, directory = sys.argv[1:]
    runtime = Path(directory)
    try:
        {"load": load, "unload": unload}[action](runtime)
    except (OSError, LookupError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"KWin caret provider {action} failed: {error}", file=sys.stderr)
        sys.exit(1)
