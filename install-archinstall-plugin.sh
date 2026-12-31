#!/usr/bin/env bash
# install-archinstall-plugin.sh — register the lamboot archinstall
# plugin without pip.
#
# Why this exists: archinstall 4.x's plugin loader only auto-loads
# plugins registered via Python's `importlib.metadata.entry_points()`
# under group "archinstall.plugin". A bare `lamboot_plugin.py` file in
# /usr/share/archinstall/plugins/ is NOT discovered.
#
# To register an entry point, the plugin must look like an installed
# Python package: a .dist-info/ directory next to the source file
# containing METADATA + entry_points.txt. The standard way to produce
# this is `pip install` from a pyproject.toml, but archiso (the Arch
# Linux live ISO) ships archinstall but NOT pip — which is the
# environment we most need to work in.
#
# This script writes the .dist-info/ manually. It's small, has no
# dependencies beyond core utilities, and is verified against
# Python 3.11–3.14.
#
# Output (default target — the running Python's site-packages):
#   <site-packages>/lamboot_plugin.py
#   <site-packages>/lamboot_archinstall_plugin-<VER>.dist-info/
#       METADATA
#       entry_points.txt
#       WHEEL
#       RECORD
#       INSTALLER
#
# After running: `archinstall` (no flags) discovers the plugin and
# the Bootloader menu shows `lamboot` as an option.

set -euo pipefail

# ── Args / config ──────────────────────────────────────────────────────

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_PLUGIN="${SCRIPT_DIR}/lamboot_plugin.py"

PYTHON="${PYTHON:-python3}"

# Allow caller to override the install target. Default: site-packages of
# the running Python (which is what archinstall will read).
if [[ -n "${PREFIX:-}" ]]; then
    # Used by PKGBUILD: PREFIX="$pkgdir" yields a stage tree.
    SITE_PACKAGES="${PREFIX}$(${PYTHON} -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')"
else
    SITE_PACKAGES="$(${PYTHON} -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')"
fi

# Pull version from the plugin file so we don't fork-drift.
VERSION="$(grep -oE '__plugin_version__\s*=\s*"[^"]*"' "${SOURCE_PLUGIN}" \
            | head -1 | cut -d'"' -f2)"
[[ -n "${VERSION}" ]] || {
    echo "install-archinstall-plugin: cannot extract __plugin_version__ from ${SOURCE_PLUGIN}" >&2
    exit 1
}

DIST_INFO="${SITE_PACKAGES}/lamboot_archinstall_plugin-${VERSION}.dist-info"

# ── Sanity checks ──────────────────────────────────────────────────────

if [[ ! -f "${SOURCE_PLUGIN}" ]]; then
    echo "install-archinstall-plugin: source file missing: ${SOURCE_PLUGIN}" >&2
    exit 1
fi

if [[ ! -d "${SITE_PACKAGES}" ]]; then
    mkdir -p "${SITE_PACKAGES}"
fi

# ── Stage files ────────────────────────────────────────────────────────

# 1. The plugin source.
install -m 0644 "${SOURCE_PLUGIN}" "${SITE_PACKAGES}/lamboot_plugin.py"

# 2. The dist-info directory.
mkdir -p "${DIST_INFO}"
chmod 0755 "${DIST_INFO}"

# METADATA — Python packaging spec PEP 314 / PEP 566. Minimum: Name,
# Version, Metadata-Version. Including Summary/License/Requires-Python
# for completeness so `pip show lamboot-archinstall-plugin` reports
# something useful even though we didn't install via pip.
cat > "${DIST_INFO}/METADATA" <<EOF
Metadata-Version: 2.1
Name: lamboot-archinstall-plugin
Version: ${VERSION}
Summary: archinstall plugin: install LamBoot as the bootloader during Arch Linux guided installs
Author-email: Lamberson Co <greg@lamco.io>
License: MIT OR Apache-2.0
Requires-Python: >=3.11
Home-page: https://github.com/lamco-admin/lamboot
Classifier: Development Status :: 4 - Beta
Classifier: Environment :: Console
Classifier: Operating System :: POSIX :: Linux
Classifier: Programming Language :: Python :: 3
Classifier: Topic :: System :: Boot

LamBoot archinstall plugin. See
https://github.com/lamco-admin/lamboot/tree/main/packaging/installers/archinstall
for documentation.
EOF

# entry_points.txt — this is the file importlib.metadata reads to
# enumerate entry points. The format is INI-like; group names are
# section headers, entry names are keys, dotted-path module:obj is the
# value.
cat > "${DIST_INFO}/entry_points.txt" <<'EOF'
[archinstall.plugin]
lamboot = lamboot_plugin:Plugin
EOF

# WHEEL — declares this was installed from a wheel-like layout. Optional
# for entry_points scanning but pip/build tools expect it.
cat > "${DIST_INFO}/WHEEL" <<EOF
Wheel-Version: 1.0
Generator: install-archinstall-plugin.sh (manual dist-info writer)
Root-Is-Purelib: true
Tag: py3-none-any
EOF

# INSTALLER — pip uses this to know whether to manage the package.
# Marking ourselves as a non-pip installer keeps `pip uninstall` from
# touching our files; uninstall is via the matching uninstall script.
cat > "${DIST_INFO}/INSTALLER" <<EOF
lamboot-tools-install-archinstall-plugin.sh
EOF

# RECORD — file inventory with sha256 hashes. Format: <path>,<hash>,<size>
# where the hash is "sha256=<base64nopadding>" or empty for METADATA.
# We compute hashes for the plugin source and entry_points so a
# downstream `pip check` (if ever invoked) finds nothing inconsistent.
record_entry() {
    local rel="$1"
    local abs="$2"
    if [[ -f "${abs}" ]]; then
        local size
        local hash
        size=$(stat -c%s "${abs}")
        hash=$(${PYTHON} - "${abs}" <<'PY'
import base64, hashlib, sys
with open(sys.argv[1], "rb") as f:
    h = hashlib.sha256(f.read()).digest()
print("sha256=" + base64.urlsafe_b64encode(h).rstrip(b"=").decode())
PY
)
        printf '%s,%s,%d\n' "${rel}" "${hash}" "${size}"
    else
        printf '%s,,\n' "${rel}"
    fi
}

{
    record_entry "lamboot_plugin.py"                                "${SITE_PACKAGES}/lamboot_plugin.py"
    record_entry "lamboot_archinstall_plugin-${VERSION}.dist-info/METADATA"        "${DIST_INFO}/METADATA"
    record_entry "lamboot_archinstall_plugin-${VERSION}.dist-info/entry_points.txt" "${DIST_INFO}/entry_points.txt"
    record_entry "lamboot_archinstall_plugin-${VERSION}.dist-info/WHEEL"           "${DIST_INFO}/WHEEL"
    record_entry "lamboot_archinstall_plugin-${VERSION}.dist-info/INSTALLER"       "${DIST_INFO}/INSTALLER"
    printf 'lamboot_archinstall_plugin-%s.dist-info/RECORD,,\n' "${VERSION}"
} > "${DIST_INFO}/RECORD"

# ── Verify ─────────────────────────────────────────────────────────────

echo "[ok] installed lamboot_plugin.py + dist-info to ${SITE_PACKAGES}"

# Self-test only when not staging into a PKGBUILD pkgdir. Inside
# PKGBUILD the site-packages we wrote to is under \$pkgdir/usr/lib/...
# and the running Python's import path doesn't include it.
if [[ -z "${PREFIX:-}" ]]; then
    if "${PYTHON}" -c '
from importlib.metadata import entry_points
eps = list(entry_points().select(group="archinstall.plugin"))
print("archinstall.plugin entry points:")
for e in eps:
    print(f"  - {e.name} = {e.value}")
if any(e.name == "lamboot" for e in eps):
    print("[ok] lamboot entry point registered")
else:
    print("[FAIL] lamboot entry point NOT visible")
    raise SystemExit(1)
'; then
        :
    else
        echo "install-archinstall-plugin: entry-point self-test failed" >&2
        exit 1
    fi
fi

cat <<EOF

To use:

    archinstall

The Bootloader menu will list 'lamboot' alongside Systemd-boot, Grub, etc.
The plugin's on_install hook fires post-pacstrap and runs:

    lamboot-install --root /mnt --signed --no-prompt --json

(lamboot-install must be on PATH in the live env or in the target rootfs.)

EOF
