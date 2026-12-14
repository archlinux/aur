#!/usr/bin/python
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time

PYTHON = "/usr/bin/python"


def run(*args, timeout=15, **kwargs):
    return subprocess.run(args, check=True, timeout=timeout, **kwargs)


def verify_caret_movement(payload):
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


def verify_in_private_session(payload):
    with tempfile.TemporaryDirectory(prefix="cpis-bus-", dir="/tmp") as path:
        stage = Path(path)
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
            "--private-bus", payload, env=test_env, timeout=65)


if __name__ == "__main__":
    if sys.argv[1] == "--private-bus":
        verify_caret_movement(Path(sys.argv[2]))
    else:
        verify_in_private_session(Path(sys.argv[1]))
