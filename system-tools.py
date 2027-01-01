"""Build a pm store whose tools are the system's own binaries.

Usage: python system-tools.py <hermes tree> <store dir> <extra,...> <hermes-asr archive>

Hermes resolves node, npm, ffmpeg, ripgrep, python and uv through pm, which
never counts a copy on PATH. Lazy installs are off here, so each tool in
TOOLS gets a store entry of symlinks into /usr/bin, recorded in facts.json
under the pin of pm/lock.json. A manifest.json beside the store selects pm's
bundled layout. Optional tools (the browser and others) still go to the
user's ~/.hermes/tools.

hermes-asr (local speech-to-text) is the exception: Arch has no package of it,
so the store holds pm's pinned archive, unpacked as pm does it.

python and uv serve uvx MCP servers. keep-venv-interpreter.patch keeps
Hermes itself on the venv.

Only node and npm get pm's PATH env. pm puts their dirs first on PATH for
every process Hermes starts, ahead of nvm or volta. The other tools stay off
PATH, so they do not shadow the user's own python3, ffmpeg or rg for bare MCP
commands.

facts.json also records the venv's extras as pm's selection. A plugin without
Python dependencies then keeps the venv in use. A plugin with them gets an
environment with these extras and its own dependencies.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

tree, store = Path(sys.argv[1]), Path(sys.argv[2])
extras = sorted(sys.argv[3].split(","))
asr_archive = Path(sys.argv[4])
# Resolved: the symlinks store this path as written.
sysbin = Path("/usr/bin").resolve()
sys.path.insert(0, str(tree))

# pm finds its store through the stamp's runtimeDir, the installed path: on
# a machine that has the package installed, it would judge that store.
# Pointed at this one, with the manifest in place, it judges the layout built
# here.
store.mkdir(parents=True)
(store.parent / "manifest.json").write_text(
    json.dumps({"comment": "selects pm's bundled layout for the system-tools store"}) + "\n")
os.environ["HERMES_RUNTIME_DIR"] = str(store.resolve())

from pm import paths  # noqa: E402
from pm.install import current_target  # noqa: E402
from pm.lock import Facts, Lockfile  # noqa: E402
from pm.packages import Venv  # noqa: E402
from pm.registry import get_package, tool_roots, walk  # noqa: E402
from pm.store import tree_digest  # noqa: E402

# pm package -> system commands in its store entry. The first one is the
# binary pm resolves, the others ship next to it.
TOOLS = {
    "node": ("node",),
    "npm": ("npm", "npx"),
    "ffmpeg": ("ffmpeg", "ffprobe"),
    "ripgrep": ("rg",),
    "python": ("python3",),
    "uv": ("uv", "uvx"),
}
ON_PATH = ("node", "npm")

target = current_target()
lockfile = Lockfile(paths.lockfile_path())  # the lock of the tree imported above
# What pm publishes for this tree in the layout built here (its own
# selection), plus uv for uvx. A tool upstream adds or drops must be decided
# on here, not skipped silently.
expected = {dep.name for dep in walk(tool_roots(lockfile.names()) + ["uv"])
            if dep.missing_reason(target) is None}
if expected != set(TOOLS):
    sys.exit(f"system-tools: pm now requires {sorted(expected)}, TOOLS lists {sorted(TOOLS)}")

facts = Facts(store / "facts.json")
for name, commands in TOOLS.items():
    package = get_package(name)
    version = lockfile.version(name)
    entry = store / package.store_entry(version, target)
    binary = package.binary(entry, target)
    if binary is None:
        sys.exit(f"system-tools: pm names no binary for {name}")
    for command in commands:
        source = sysbin / command
        if not source.exists():
            sys.exit(f"system-tools: {source} is missing (needed for {name})")
        binary.parent.mkdir(parents=True, exist_ok=True)
        (binary.parent / command).symlink_to(source)
    if not binary.exists():
        sys.exit(f"system-tools: {binary} was not created for {name}")
    env = package.env(entry, target) if name in ON_PATH else {}
    facts.record(name, version, entry.name, env, store,
                 target=target, artifacts=[a["sha256"] for a in lockfile.artifacts(name, target)],
                 digest=tree_digest(entry))
    print(f"system-tools: {name} {version} -> {', '.join(commands)}")
name = "hermes-asr"
package, version = get_package(name), lockfile.version(name)
pinned = [a["sha256"] for a in lockfile.artifacts(name, target)]
if [hashlib.sha256(asr_archive.read_bytes()).hexdigest()] != pinned:
    sys.exit(f"system-tools: pm pins {name} {version} ({', '.join(pinned)}), PKGBUILD ships "
             f"{asr_archive.name}: move _asrver and its checksum")
entry = store / package.store_entry(version, target)
package.unpack(asr_archive, entry, target)
if reason := package.verify(entry, target):
    sys.exit(f"system-tools: {name}: {reason}")
facts.record(name, version, entry.name, {}, store, target=target, artifacts=pinned, digest=tree_digest(entry))
print(f"system-tools: {name} {version}")
# The stamp depends on uv.lock, the packaging files, the extras and the Python
# pin, not on the tree's path: the installed tree computes the same one.
facts.record_state("venv", Venv(tree.resolve()).expected_stamp(extras, plugin_dirs=[]), extras)
print(f"system-tools: venv selection {', '.join(extras)}")
