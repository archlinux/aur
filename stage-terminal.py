#!/usr/bin/env python3
"""Stage the source Terminal using upstream's authoritative payload lists."""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path


def copy_item(source: Path, destination: Path, ignore) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, destination, ignore=ignore)
    else:
        shutil.copy2(source, destination)


def main() -> int:
    repository = Path(sys.argv[1]).resolve()
    destination = Path(sys.argv[2]).resolve()
    packaging_script = repository / "tools" / "packaging" / "package_terminal.py"
    release_manifest = repository / "docs" / "data" / "release.json"

    version = json.loads(release_manifest.read_text(encoding="utf-8"))["control_version"]
    if not isinstance(version, str) or not version:
        raise SystemExit(f"invalid control_version in {release_manifest}")

    spec = importlib.util.spec_from_file_location("strata_package_terminal", packaging_script)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {packaging_script}")
    package_terminal = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(package_terminal)

    destination.mkdir(parents=True)
    for item in package_terminal.PAYLOAD:
        copy_item(
            package_terminal.source_of(item),
            destination / item,
            package_terminal.ignore,
        )

    tools = destination / "tools"
    tools.mkdir(exist_ok=True)
    for item in package_terminal.TOOLS_SUBSET:
        shutil.copy2(repository / "terminal" / "tools" / item, tools / item)

    package_terminal.add_installer(destination)
    (destination / "VERSION").write_text(version + "\n", encoding="utf-8")

    launcher = destination / "bin" / "strata"
    launcher.parent.mkdir(exist_ok=True)
    shutil.copy2(repository / "terminal" / "bin" / "strata", launcher)
    launcher.chmod(0o755)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
