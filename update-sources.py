# SPDX-FileCopyrightText: Arch Linux contributors
# SPDX-License-Identifier: 0BSD

import hashlib
import re
import shlex
import sys
import tomllib
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen


def main():
    pkgbuild = Path("PKGBUILD")
    original = pkgbuild.read_text()
    package_version = re.search(r"(?m)^pkgver=([^\s]+)$", original)
    server_version = re.search(r"(?m)^_serverver=([^\s]+)$", original)
    sources = re.search(r"(?m)^source=\(([^)]*)\)", original)
    checksums = re.search(r"(?m)^sha256sums=\(([^)]*)\)", original)
    if not all((package_version, server_version, sources, checksums)):
        sys.exit("Could not find the package version, server version, sources, or checksums in PKGBUILD")

    source_entries = shlex.split(sources[1], comments=True)
    server_indices = [
        index for index, source in enumerate(source_entries)
        if source.partition("::")[2].startswith("https://dl.strem.io/server/")
    ]
    checksum_entries = list(re.finditer(r"\S+", checksums[1]))
    if len(server_indices) != 1 or len(checksum_entries) != len(source_entries):
        sys.exit("Could not identify the server.js checksum in PKGBUILD")

    pkgver = package_version[1].replace("_", "-")
    manifest_url = f"https://raw.githubusercontent.com/Stremio/stremio-linux-shell/v{pkgver}/Cargo.toml"
    with urlopen(manifest_url, timeout=30) as response:
        manifest = tomllib.loads(response.read().decode("utf-8"))
    server_tag = manifest.get("package", {}).get("metadata", {}).get("server", {}).get("version")
    if not isinstance(server_tag, str) or not re.fullmatch(r"v\d+\.\d+\.\d+(?:[-+][\w.+-]+)?", server_tag):
        sys.exit(f"Invalid server version in {manifest_url}: {server_tag!r}")

    server_url = f"https://dl.strem.io/server/{server_tag}/desktop/server.js"
    with urlopen(server_url, timeout=60) as response:
        checksum = hashlib.file_digest(response, "sha256").hexdigest()

    entry = checksum_entries[server_indices[0]]
    start = checksums.start(1) + entry.start()
    end = checksums.start(1) + entry.end()
    updated = (
        f"{original[:server_version.start(1)]}{server_tag[1:]}"
        f"{original[server_version.end(1):start]}'{checksum}'{original[end:]}"
    )

    if updated != original:
        with TemporaryDirectory(dir=pkgbuild.parent) as directory:
            replacement = Path(directory) / pkgbuild.name
            replacement.write_text(updated)
            replacement.chmod(pkgbuild.stat().st_mode)
            replacement.replace(pkgbuild)

    print(f"Stremio Shell {pkgver}: server.js {server_tag} ({checksum})")


if __name__ == "__main__":
    main()
