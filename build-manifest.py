import hashlib
import json
from pathlib import Path
import re
import sys


def main(output):
    header = Path("/usr/include/kwin/config-kwin.h").read_text()
    kwin_version = re.search(r'^#define KWIN_PLUGIN_VERSION_STRING "([^\"]+)"$', header, re.M)
    if not kwin_version:
        raise RuntimeError("Cannot find the KWin plugin API version in the installed headers")
    qt_header = Path("/usr/include/qt6/QtCore/qconfig.h").read_text()
    qt_version = re.search(r'^#define QT_VERSION_STR "([^"]+)"$', qt_header, re.M)
    if not qt_version:
        raise RuntimeError("Cannot find the Qt version in the installed headers")
    library_names = (
        "libkwin.so.6", "libQt6Core.so.6", "libQt6DBus.so.6", "libQt6Gui.so.6",
        "libQt6Network.so.6", "libQt6Qml.so.6", "libQt6Widgets.so.6",
        "libKF6ConfigCore.so.6", "libKF6WindowSystem.so.6",
    )
    manifest = {
        "runtime": {
            "KWin version": kwin_version[1],
            "Qt Version": qt_version[1],
            "Qt compile version": qt_version[1],
        },
        "libraries": {},
    }
    for name in library_names:
        path = Path("/usr/lib") / name
        with path.open("rb") as stream:
            manifest["libraries"][str(path)] = hashlib.file_digest(stream, "sha256").hexdigest()
    Path(output).write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
