#!/usr/bin/python
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

PYTHON = "/usr/bin/python"
INSTALLED = Path("/usr/lib/fcitx5-sogou-caret-fix")
SYSTEM_CACHE = Path("/var/cache/fcitx5-sogou-caret-fix")
SMOKE_SCRIPT = Path(__file__).with_name("cpis-caret-smoke.py")
INPUTS = (
    "CMakeLists.txt", "position.c", "caretprobe.cpp", "build-manifest.py",
    "kwin-anchor.py", "monitor.qml", "qmldir",
)
BUILD_TOOLS = {
    "cmake": ("/usr/bin/cmake",),
    "gcc": ("/usr/bin/cc", "/usr/bin/c++"),
    "make": ("/usr/bin/make",),
    "pkgconf": ("/usr/bin/pkg-config",),
}


def run(*args, timeout=15, **kwargs):
    return subprocess.run(args, check=True, timeout=timeout, **kwargs)


def build_and_verify(inputs, stage, manifest, smoke_script):
    print("Qt or KWin libraries changed; rebuilding the caret plugin", flush=True)
    build = stage / "build"
    run("/usr/bin/cmake", "-G", "Unix Makefiles", "-S", inputs, "-B", build,
        "-DCMAKE_BUILD_TYPE=Release", timeout=60)
    run("/usr/bin/cmake", "--build", build, "--target", "cpiswaylandanchor", "--parallel", "2", timeout=120)
    payload = stage / "payload"
    (payload / "probe").mkdir(parents=True)
    shutil.copyfile(manifest, payload / "abi.json")
    for name in ("kwin-anchor.py", "monitor.qml"):
        shutil.copyfile(inputs / name, payload / name)
    shutil.copyfile(inputs / "qmldir", payload / "probe/qmldir")
    shutil.copyfile(build / "libcpiswaylandanchor.so", payload / "probe/libcpiswaylandanchor.so")
    run(PYTHON, smoke_script, payload, timeout=75)
    return payload


def select_payload(source, cache, stage, prebuild=False):
    inputs = stage / "src"
    inputs.mkdir()
    for name in INPUTS:
        shutil.copyfile(source / name, inputs / name)
    smoke_script = stage / SMOKE_SCRIPT.name
    shutil.copyfile(SMOKE_SCRIPT, smoke_script)
    manifest = stage / "abi.json"
    run(PYTHON, inputs / "build-manifest.py", manifest)

    abi = manifest.read_bytes()
    key = hashlib.sha256(abi)
    key.update(Path(__file__).read_bytes())
    key.update(hashlib.sha256(smoke_script.read_bytes()).digest())
    for name in INPUTS:
        key.update(hashlib.sha256((inputs / name).read_bytes()).digest())
    cached = cache / key.hexdigest()
    for candidate in (SYSTEM_CACHE / cached.name, cached):
        manifest_file = candidate / "abi.json"
        if manifest_file.is_file() and manifest_file.read_bytes() == abi:
            print(f"Reusing tested caret plugin {candidate}", flush=True)
            return candidate
    if json.loads(abi) == json.loads((INSTALLED / "abi.json").read_bytes()):
        print("Installed build matches the current libraries", flush=True)
        return INSTALLED
    missing = [name for name, paths in BUILD_TOOLS.items()
               if not all(os.access(path, os.X_OK) for path in paths)]
    if missing:
        print(f"Keeping off-screen correction only: optional build tools unavailable ({', '.join(missing)})",
              flush=True)
        return None
    if cached.exists():
        raise RuntimeError(f"Unexpected contents in build cache {cached}")

    payload = build_and_verify(inputs, stage, manifest, smoke_script)
    run(PYTHON, inputs / "build-manifest.py", manifest)
    if manifest.read_bytes() != abi:
        raise RuntimeError("System libraries changed while the plugin was being built")
    if prebuild:
        payload.chmod(0o755)
        (payload / "probe").chmod(0o755)
        for file in payload.rglob("*"):
            if file.is_file():
                file.chmod(0o644)
    payload.rename(cached)
    print(f"Saved verified caret plugin {cached.name[:12]}", flush=True)
    return cached


def activate(payload, runtime):
    for attempt in range(8):
        try:
            loaded = run("/usr/bin/busctl", "--user", "--json=short", "call",
                         "org.kde.KWin", "/Scripting", "org.kde.kwin.Scripting",
                         "isScriptLoaded", "s", "cpis-candidate-caret",
                         text=True, capture_output=True, timeout=3)
            break
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            if attempt == 7:
                raise RuntimeError("KWin scripting D-Bus service is not ready") from None
            time.sleep(0.25)
    if json.loads(loaded.stdout)["data"] == [True]:
        if (runtime / "anchor.ready").is_file():
            print("Keeping the caret plugin already active in this KWin session", flush=True)
            return
        raise RuntimeError("KWin already has a caret script without a ready signal")
    module = runtime / "probe"
    if module.is_symlink():
        module.unlink()
    run(PYTHON, payload / "kwin-anchor.py", "load", runtime, timeout=25)


def main(cache, runtime=None):
    prebuild = runtime is None
    if not prebuild and (runtime.is_symlink() or not runtime.is_dir() or runtime.stat().st_uid != os.getuid()):
        raise RuntimeError("Candidate watcher does not have a user runtime directory")
    cache.mkdir(parents=True, mode=0o700, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".build-", dir=cache) as directory:
        payload = select_payload(INSTALLED / "src", cache, Path(directory), prebuild)
        if not prebuild and payload is not None:
            activate(payload, runtime)


if __name__ == "__main__":
    try:
        if sys.argv[1] == "--smoke":
            run(PYTHON, SMOKE_SCRIPT, Path(sys.argv[2]), timeout=75)
        elif sys.argv[1] == "--prebuild":
            main(SYSTEM_CACHE)
        else:
            main(Path(sys.argv[2]), Path(sys.argv[1]))
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Caret plugin refresh failed: {error}", file=sys.stderr)
        sys.exit(1)
