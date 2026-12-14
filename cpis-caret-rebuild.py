#!/usr/bin/python
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time

PYTHON = "/usr/bin/python"
INSTALLED = Path("/usr/lib/fcitx5-sogou-caret-fix")
SYSTEM_CACHE = Path("/var/cache/fcitx5-sogou-caret-fix")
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


def smoke(payload):
    with tempfile.TemporaryDirectory(prefix="cpis-smoke-", dir="/tmp") as path:
        temp = Path(path)
        for name in ("home", "run", "anchor"):
            (temp / name).mkdir(mode=0o700)
        env = {
            "PATH": "/usr/bin", "HOME": str(temp / "home"), "LC_ALL": "C.UTF-8",
            "XDG_RUNTIME_DIR": str(temp / "run"), "LIBGL_ALWAYS_SOFTWARE": "1",
            "QT_QUICK_BACKEND": "software",
            "DBUS_SESSION_BUS_ADDRESS": os.environ["DBUS_SESSION_BUS_ADDRESS"],
        }
        for name in ("CONFIG", "CACHE", "DATA", "STATE"):
            env[f"XDG_{name}_HOME"] = str(temp / name.lower())

        ime = temp / "ime"
        ime.write_text("#!/bin/sh\nexec /usr/bin/fcitx5 --disable=sogou-ime-ng-fcitx5-kylin-desktop-addon,xcb,xim\n")
        ime.chmod(0o700)
        fixture = temp / "fixture.qml"
        fixture.write_text("""import QtQuick
import QtQuick.Window
Window {
    width: 620; height: 480; visible: true
    TextInput { id: first; x: 70; y: 90; width: 180; height: 32; text: "first"; font.pixelSize: 22; focus: true }
    TextInput { id: second; x: 320; y: 280; width: 180; height: 32; text: "second"; font.pixelSize: 22 }
    Timer { interval: 800; repeat: true; running: true; onTriggered: {
        const field = first.activeFocus ? second : first
        field.forceActiveFocus()
        field.cursorPosition = 2
    } }
}
""")
        children = []

        def start(name, args, process_env):
            with (temp / f"{name}.log").open("w") as log:
                process = subprocess.Popen(
                    args, env=process_env, stdout=log, stderr=log, start_new_session=True,
                )
            children.append(process)
            return process

        anchor = temp / "anchor"
        socket = "cpis-test"
        try:
            kwin = start("kwin", [
                "/usr/bin/kwin_wayland", "--virtual", "--socket", socket,
                "--no-lockscreen", "--width", "960", "--height", "640", "--inputmethod", ime,
            ], env)
            for _ in range(50):
                if kwin.poll() is not None:
                    raise RuntimeError("Private KWin exited")
                if (temp / "run" / socket).is_socket():
                    break
                time.sleep(0.15)
            else:
                raise RuntimeError("Private Wayland socket did not appear")
            run(PYTHON, payload / "kwin-anchor.py", "load", anchor, env=env)
            start("client", ["/usr/bin/qml6", fixture],
                  dict(env, WAYLAND_DISPLAY=socket, QT_QPA_PLATFORM="wayland"))
            locations = set()
            for _ in range(100):
                try:
                    values = tuple(map(int, (anchor / "anchor").read_text().split()))
                    if len(values) == 4:
                        locations.add(values[:2])
                except FileNotFoundError:
                    pass
                if len(locations) >= 2:
                    break
                time.sleep(0.1)
            else:
                raise RuntimeError(f"Private KWin did not report both caret locations: {locations}")
            run(PYTHON, payload / "kwin-anchor.py", "unload", anchor, env=env)
            if (anchor / "anchor.ready").exists():
                raise RuntimeError("Private KWin did not unload the plugin")
            print(f"Private Wayland test passed at {sorted(locations)}", flush=True)
        except (OSError, RuntimeError, subprocess.SubprocessError):
            for name in ("kwin", "client"):
                log = temp / f"{name}.log"
                if log.exists():
                    print("\n".join(log.read_text(errors="replace").splitlines()[-12:]), file=sys.stderr)
            raise
        finally:
            for process in reversed(children):
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait(timeout=3)


def select_payload(source, cache, stage, prebuild=False):
    inputs = stage / "src"
    inputs.mkdir()
    for name in INPUTS:
        shutil.copyfile(source / name, inputs / name)
    manifest = stage / "abi.json"
    run(PYTHON, inputs / "build-manifest.py", manifest)

    abi = manifest.read_bytes()
    key = hashlib.sha256(abi)
    key.update(Path(__file__).read_bytes())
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
    test_home = stage / "test-home"
    test_home.mkdir(mode=0o700)
    bus_config = stage / "test-bus.conf"
    bus_config.write_text("""<busconfig>
  <type>session</type>
  <listen>unix:tmpdir=/tmp</listen>
  <auth>EXTERNAL</auth>
  <policy context="default">
    <allow send_destination="*"/>
    <allow receive_sender="*"/>
    <allow own="*"/>
  </policy>
</busconfig>
""")
    test_env = {"PATH": "/usr/bin", "HOME": str(test_home), "LC_ALL": "C.UTF-8"}
    run("/usr/bin/dbus-run-session", f"--config-file={bus_config}", "--", PYTHON, Path(__file__).resolve(),
        "--smoke", payload, env=test_env, timeout=65)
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
            smoke(Path(sys.argv[2]))
        elif sys.argv[1] == "--prebuild":
            main(SYSTEM_CACHE)
        else:
            main(Path(sys.argv[2]), Path(sys.argv[1]))
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Caret plugin refresh failed: {error}", file=sys.stderr)
        sys.exit(1)
