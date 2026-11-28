#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
release="$(curl --fail --silent --show-error https://api.github.com/repos/google/dawn/releases/latest)"
tag="$(jq -r '.tag_name' <<<"$release")"
revision="$(jq -r '.body | capture("\\+log/(?<revision>[0-9a-f]+)").revision' <<<"$release")"
file="Dawn-${revision}-ubuntu-latest-Release.tar.gz"
url="https://github.com/google/dawn/releases/download/${tag}/${file}"
sha256="$(curl --fail --location --silent --show-error "$url" | sha256sum | awk '{print $1}')"

python3 - "$tag" "$revision" "$sha256" <<'PY'
from pathlib import Path
import re
import sys

path = Path("PKGBUILD")
text = path.read_text()
tag, revision, sha256 = sys.argv[1:]
text = re.sub(r"^pkgver=.*$", f"pkgver={tag.removeprefix('v')}", text, flags=re.M)
text = re.sub(r"^_revision=.*$", f"_revision={revision}", text, flags=re.M)
text = re.sub(r"^sha256sums=\('[0-9a-f]+'\)$", f"sha256sums=('{sha256}')", text, flags=re.M)
path.write_text(text)
PY

printf 'Updated to %s (%s).\n' "$tag" "$revision"
