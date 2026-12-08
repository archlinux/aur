"""Build a pm store whose required tools are the system's own binaries.

Usage: python system-tools.py <hermes tree> <store dir> <extra,...> [<system bin dir>]

Since v0.21.6 Hermes resolves node, npm, ffmpeg, ripgrep, python and uv
through its package manager (pm), which never counts a PATH copy: without a
pm store the TUI and npx/uvx MCP servers fail (lazy installs are disabled
here). A partial per-user store makes every start warn "install out of
sync". Each tool in TOOLS gets a store entry of symlinks into the system bin
dir, recorded in facts.json under the pin the lockfile names, so pm treats
the tools from depends=() as installed. A manifest.json beside the store
selects pm's bundled layout: optional tools (browser, ...) still go to the
user's own ~/.hermes/tools. This layout needs no build-only tool (pnpm): the
package ships prebuilt UIs.

python and uv serve uvx MCP servers and pm's own runtime. Upstream would also
run Hermes's children and service units on a store python, without the venv;
keep-venv-interpreter.patch turns that off for this package.

Only node and npm keep pm's PATH env: npx/node MCP servers find them through
it. pm.activate() also puts these two dirs first on PATH for every process
Hermes starts, so its children run the system node and npm even when the
user's PATH prefers another one (nvm, volta); that is upstream's store-first
design. The others carry no env, so pm puts no dir of theirs on PATH: Hermes
only steps past PATH dirs inside its home when it resolves a user's bare MCP
command, so such dirs would shadow the user's own python3, ffmpeg or rg there.
Lookups through pm get the store binary directly.

facts.json also records the venv's extras as pm's selection, as upstream's
bundles do. Without it, installing any plugin made pm build an environment in
the user's home with the core alone, which every later start ran instead of
the venv. Now a plugin without Python dependencies leaves the venv in use. One
with them gets an environment with these extras and its own dependencies: pm
builds python-olm (matrix-e2ee) there, which needs base-devel.
"""
import json
import os
import sys
import tempfile
from pathlib import Path

tree, store = Path(sys.argv[1]), Path(sys.argv[2])
extras = sorted(sys.argv[3].split(","))
# Resolved: the symlinks store this path as written.
sysbin = Path(sys.argv[4] if len(sys.argv) > 4 else "/usr/bin").resolve()
sys.path.insert(0, str(tree))

# pm finds its store through the stamp's runtimeDir, the installed path: on
# a machine that has the package installed, it would judge that store.
# Pointed at this one, with the manifest in place, it judges the layout built
# here. pm also records each pin in its home: a throwaway one keeps that out
# of the builder's home.
store.mkdir(parents=True)
(store.parent / "manifest.json").write_text(
    json.dumps({"comment": "selects pm's bundled layout for the system-tools store"}) + "\n")
os.environ["HERMES_RUNTIME_DIR"] = str(store.resolve())
home = tempfile.TemporaryDirectory(prefix="system-tools-")  # removed at exit
os.environ["HERMES_HOME"] = home.name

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
# The stamp depends on uv.lock, the packaging files, the extras and the Python
# pin, not on the tree's path: the installed tree computes the same one.
facts.record_state("venv", Venv(tree.resolve()).expected_stamp(extras, plugin_dirs=[]), extras)
print(f"system-tools: venv selection {', '.join(extras)}")
(store / "facts.json").chmod(0o644)
