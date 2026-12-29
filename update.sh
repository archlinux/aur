#!/usr/bin/env bash
# Update radiance-inference, radiance-inference-opencast, and
# radiance-inference-ktq from update.conf.
#   ./update.sh --check     report only, no edits
#   ./update.sh             detect upstream, then apply + build
#   ./update.sh --apply     apply update.conf as edited, then build
#   ./update.sh --apply --no-build
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG="$SCRIPT_DIR/update.conf"
MODE="auto"
NO_BUILD=0
REUSE_ENGINE=0

usage() {
  echo "usage: $0 [--check|--dry-run] | [--apply [--no-build]] [--reuse-engine]" >&2
  exit 2
}

while (( $# )); do
  case "$1" in
    --check|--dry-run) MODE="check" ;;
    --apply) MODE="apply" ;;
    --no-build) NO_BUILD=1 ;;
    --reuse-engine) REUSE_ENGINE=1 ;;
    -h|--help) usage ;;
    *) usage ;;
  esac
  shift
done

# sha256sum: archive verification; llvm-readelf/strings: fatbin and
# gfx1201 checks; nm/objdump: ABI constant fallback probe.
for tool in curl jq python3 makepkg bsdtar cc sha256sum llvm-readelf strings nm objdump; do
  command -v "$tool" >/dev/null 2>&1 || { echo "missing required tool: $tool" >&2; exit 1; }
done
[[ -f "$CONFIG" ]] || { echo "missing $CONFIG" >&2; exit 1; }

# shellcheck disable=SC1090
set -a; source "$CONFIG"; set +a

resolve_dir() {
  local d="$1"
  [[ "$d" = /* ]] && { printf '%s\n' "$d"; return; }
  printf '%s\n' "$(cd "$SCRIPT_DIR/$d" && pwd)"
}
RADIANCE_DIR="$(resolve_dir "$RADIANCE_DIR")"
OPENCAST_DIR="$(resolve_dir "$OPENCAST_DIR")"
KTQ_DIR="$(resolve_dir "$KTQ_DIR")"
GPU_TARGETS="${GPU_TARGETS:-gfx1201}"

WORK_ROOT="${UPDATE_WORK_ROOT:-${TMPDIR:-/tmp}}"
mkdir -p "$WORK_ROOT"
WORK="$(mktemp -d "$WORK_ROOT/radiance-update.XXXXXX")"
RESTORE=0

# Restore is done only by the EXIT trap, exactly once. A failed restore
# leaves RESTORE set and the backups in place for manual recovery.
restore_one() {
  local target_dir="$1" backup_dir="$2" rc=0
  cp -f "$backup_dir/PKGBUILD" "$target_dir/PKGBUILD" || rc=1
  rm -f "$target_dir/.SRCINFO.tmp" || rc=1
  if [[ -f "$backup_dir/.SRCINFO.absent" ]]; then
    rm -f "$target_dir/.SRCINFO" || rc=1
  elif [[ -f "$backup_dir/.SRCINFO" ]]; then
    cp -f "$backup_dir/.SRCINFO" "$target_dir/.SRCINFO" || rc=1
  fi
  return "$rc"
}

restore_backups() {
  (( RESTORE )) || return 0
  echo "update.sh: restoring backed-up recipes" >&2
  local rc=0
  restore_one "$RADIANCE_DIR" "$WORK/backup/radiance" || rc=1
  restore_one "$OPENCAST_DIR" "$WORK/backup/opencast" || rc=1
  restore_one "$KTQ_DIR" "$WORK/backup/ktq" || rc=1
  cp -f "$WORK/backup/update.conf" "$CONFIG" || rc=1
  if (( rc == 0 )); then
    RESTORE=0
  else
    echo "update.sh: restore failed; backups preserved in $WORK" >&2
  fi
  return "$rc"
}

on_exit() {
  local rc=$?
  if (( RESTORE )) && (( rc != 0 )); then
    restore_backups || true
    (( RESTORE )) && return
  fi
  rm -rf "$WORK"
}
trap on_exit EXIT

die() { echo "update.sh: $*" >&2; exit 1; }

pkgbuild_value() {
  grep -E "^$2=" "$1/PKGBUILD" | head -1 | cut -d= -f2- | tr -d "'\" "
}
pkgbuild_pin() {
  grep -oE 'radiance-inference=[0-9]+\.[0-9]+\.[0-9]+' "$1/PKGBUILD" | head -1 | cut -d= -f2
}


fetch_forgejo_tags() {
  local page=1 out count
  while :; do
    out="$(curl -fsSL --retry 2 --max-time 60 \
      "https://$1/api/v1/repos/$2/$3/tags?limit=100&page=$page")" \
      || return 1
    jq -r '.[] | [.name, .commit.sha, .tarball_url] | @tsv' <<<"$out"
    count="$(jq 'length' <<<"$out")"
    (( count < 100 )) && break
    page=$((page + 1))
  done
}

fetch_github_tags() {
  local page=1 out count
  while :; do
    out="$(curl -fsSL --retry 2 --max-time 60 -H 'Accept: application/vnd.github+json' \
      "https://api.github.com/repos/$1/$2/tags?per_page=100&page=$page")" \
      || return 1
    jq -r '.[] | [.name, .commit.sha] | @tsv' <<<"$out"
    count="$(jq 'length' <<<"$out")"
    (( count < 100 )) && break
    page=$((page + 1))
  done
}

cat >"$WORK/pick.py" <<'PY'
import re, sys
kind, rad = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
best = None
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t")
    if len(parts) < 2:
        continue
    name, sha = parts[0], parts[1]
    extra = parts[2] if len(parts) > 2 else ""
    if kind in ("radiance", "opencast"):
        m = re.fullmatch(r"v(\d+)\.(\d+)\.(\d+)", name)
        if not m:
            continue
        key = tuple(int(x) for x in m.groups())
    elif kind == "ktq":
        m = re.fullmatch(r"ktq-" + re.escape(rad) + r"-r(\d+)\.(\d+)\.(\d+)", name)
        if not m:
            continue
        key = tuple(int(x) for x in m.groups())
    else:
        sys.exit(2)
    if best is None or key > best[0]:
        best = (key, name, sha, extra)
if best is None:
    sys.exit(1)
print(best[1]); print(best[2]); print(best[3])
PY

pick_semver_tag() { python3 "$WORK/pick.py" "$1" "${2:-}"; }

download() {
  curl -fsSL --retry 2 --max-time 300 -o "$2" "$1" || return 1
}
sha256_of() { sha256sum "$1" | cut -d' ' -f1; }

extract_probe_files() {
  python3 - "$1" "$2" <<'PY'
import sys, tarfile
archive, dest = sys.argv[1], sys.argv[2]
with tarfile.open(archive, "r:gz") as tf:
    members = tf.getmembers()
    tops = {m.name.split("/")[0] for m in members if m.name}
    if len(tops) != 1:
        sys.exit(f"expected one top dir, got {tops}")
    top = tops.pop()
    for m in members:
        if m.isfile() and (m.name == f"{top}/CMakeLists.txt" or
                           (m.name.startswith(f"{top}/abi/") and m.name.endswith(".h"))):
            tf.extract(m, dest)
    print(top)
PY
}

probe_abi_layout() {
  local probe="$WORK/probe_abi.c" exe="$WORK/probe_abi"
  cat >"$probe" <<'EOF'
#include <stdio.h>
#include <stdint.h>
#include "rad_abi_layout.h"
int main(void) { printf("%u 0x%016lx\n", (unsigned)RAD_ABI_VERSION, (unsigned long)rad_abi_layout()); return 0; }
EOF
  cc -I"$1" "$probe" -o "$exe" || return 1
  "$exe"
}

project_version() {
  grep -E '^project\([^)]*VERSION[[:space:]]+[0-9]+\.[0-9]+\.[0-9]+' "$1" \
    | sed -E 's/.*VERSION[[:space:]]+([0-9]+\.[0-9]+\.[0-9]+).*/\1/' | head -1
}

# Reject malformed versions before any comparison, edit, or download.
# Kind-specific: plain X.Y.Z for radiance/opencast, X.Y.Z.rA.B.C for ktq.
validate_config_versions() {
  validate_version radiance "$RADIANCE_VERSION"
  validate_version opencast "$OPENCAST_VERSION"
  validate_version ktq "$KTQ_PKGVER"
}

validate_version() {
  python3 - "$1" "$2" <<'PY' || die "malformed version: '$2'"
import re, sys
kind, v = sys.argv[1], sys.argv[2]
pat = r"\d+\.\d+\.\d+\.r\d+\.\d+\.\d+" if kind == "ktq" else r"\d+\.\d+\.\d+"
if not re.fullmatch(pat, v):
    sys.exit(1)
PY
}

# Malformed input dies, never falls through.
is_older() {
  local rc=0
  python3 - "$1" "$2" "$3" <<'PY' || rc=$?
import re, sys
kind, a, b = sys.argv[1], sys.argv[2], sys.argv[3]
pat = r"(\d+)\.(\d+)\.(\d+)\.r(\d+)\.(\d+)\.(\d+)" if kind == "ktq" else r"(\d+)\.(\d+)\.(\d+)"
def parse(v):
    m = re.fullmatch(pat, v)
    if not m:
        sys.exit(2)
    return tuple(int(x) if x else 0 for x in m.groups())
sys.exit(0 if parse(a) < parse(b) else 1)
PY
  if (( rc == 2 )); then die "malformed version: '$2' or '$3'"; fi
  return "$rc"
}


DET_RADIANCE_VERSION="" DET_RADIANCE_TAG="" DET_RADIANCE_COMMIT="" DET_RADIANCE_URL=""
DET_OPENCAST_VERSION="" DET_OPENCAST_TAG="" DET_OPENCAST_COMMIT=""
DET_KTQ_TAG="" DET_KTQ_COMMIT="" DET_KTQ_PKGVER=""

detect_all() {
  local r o k
  r="$(fetch_forgejo_tags codeberg.org StillDeadcode radiance | pick_semver_tag radiance)" \
    || die "no radiance tag found"
  DET_RADIANCE_TAG="$(sed -n 1p <<<"$r")"
  DET_RADIANCE_COMMIT="$(sed -n 2p <<<"$r")"
  DET_RADIANCE_URL="$(sed -n 3p <<<"$r")"
  DET_RADIANCE_VERSION="${DET_RADIANCE_TAG#v}"

  o="$(fetch_github_tags Code000-211 RadianceOpenCast | pick_semver_tag opencast)" \
    || die "no opencast tag found"
  DET_OPENCAST_TAG="$(sed -n 1p <<<"$o")"
  DET_OPENCAST_COMMIT="$(sed -n 2p <<<"$o")"
  DET_OPENCAST_VERSION="${DET_OPENCAST_TAG#v}"

  if k="$(fetch_forgejo_tags git.stilldeadco.de ktquant radiance-ktq | pick_semver_tag ktq "$DET_RADIANCE_VERSION" 2>/dev/null)"; then
    DET_KTQ_TAG="$(sed -n 1p <<<"$k")"
    DET_KTQ_COMMIT="$(sed -n 2p <<<"$k")"
    DET_KTQ_PKGVER="$(sed -E 's/^ktq-([0-9]+\.[0-9]+\.[0-9]+)-r(.*)$/\1.r\2/' <<<"$DET_KTQ_TAG")"
  else
    echo "update.sh: no ktq tag for radiance $DET_RADIANCE_VERSION; keeping $KTQ_TAG" >&2
    DET_KTQ_TAG="$KTQ_TAG"; DET_KTQ_COMMIT="$KTQ_COMMIT"
    DET_KTQ_PKGVER="$KTQ_PKGVER"
  fi
}

check_drift() {
  local kind="$1" tag="" commit="" url="" sha=""
  case "$kind" in
    radiance) tag="$DET_RADIANCE_TAG"; commit="$DET_RADIANCE_COMMIT"; url="$DET_RADIANCE_URL"; sha="$RADIANCE_SHA256" ;;
    opencast) tag="$DET_OPENCAST_TAG"; commit="$DET_OPENCAST_COMMIT"
      url="https://github.com/Code000-211/RadianceOpenCast/archive/${commit}.tar.gz"; sha="$OPENCAST_SHA256" ;;
    ktq) tag="$DET_KTQ_TAG"; commit="$DET_KTQ_COMMIT"
      url="https://git.stilldeadco.de/ktquant/radiance-ktq/archive/${tag}.tar.gz"; sha="$KTQ_SHA256" ;;
  esac
  case "$kind" in
    radiance) [[ "$tag" == "$RADIANCE_TAG" ]] || return 0 ;;
    opencast) [[ "$tag" == "$OPENCAST_TAG" ]] || return 0 ;;
    ktq) [[ "$tag" == "$KTQ_TAG" ]] || return 0 ;;
  esac
  case "$kind" in
    radiance) [[ "$commit" == "$RADIANCE_COMMIT" ]] || die "radiance tag $tag moved: $RADIANCE_COMMIT -> $commit (review required)" ;;
    opencast) [[ "$commit" == "$OPENCAST_COMMIT" ]] || die "opencast tag $tag moved: $OPENCAST_COMMIT -> $commit (review required)" ;;
    ktq) [[ "$commit" == "$KTQ_COMMIT" ]] || die "ktq tag $tag moved: $KTQ_COMMIT -> $commit (review required)" ;;
  esac
  local f="$WORK/drift-$kind.tar.gz"
  download "$url" "$f" || die "download failed: $url"
  [[ "$(sha256_of "$f")" == "$sha" ]] \
    || die "$kind $tag checksum drift: recorded $sha, downloaded $(sha256_of "$f") (review required)"
}

report_check() {
  echo "radiance:  config $RADIANCE_TAG ($RADIANCE_COMMIT)  upstream $DET_RADIANCE_TAG ($DET_RADIANCE_COMMIT)"
  echo "opencast:  config $OPENCAST_TAG ($OPENCAST_COMMIT)  upstream $DET_OPENCAST_TAG ($DET_OPENCAST_COMMIT)"
  echo "ktq:       config $KTQ_TAG ($KTQ_COMMIT)  upstream $DET_KTQ_TAG ($DET_KTQ_COMMIT)"
  local downgrade=0
  if is_older radiance "$DET_RADIANCE_VERSION" "$RADIANCE_VERSION"; then echo "radiance: downgrade: upstream $DET_RADIANCE_VERSION < configured $RADIANCE_VERSION"; downgrade=1; fi
  if is_older opencast "$DET_OPENCAST_VERSION" "$OPENCAST_VERSION"; then echo "opencast: downgrade: upstream $DET_OPENCAST_VERSION < configured $OPENCAST_VERSION"; downgrade=1; fi
  if is_older ktq "$DET_KTQ_PKGVER" "$KTQ_PKGVER"; then echo "ktq: downgrade: upstream $DET_KTQ_PKGVER < configured $KTQ_PKGVER"; downgrade=1; fi
  if (( downgrade )); then die "upstream downgrade detected; refusing to apply"; fi
  if [[ "$DET_RADIANCE_TAG" == "$RADIANCE_TAG" && "$DET_OPENCAST_TAG" == "$OPENCAST_TAG" && "$DET_KTQ_TAG" == "$KTQ_TAG" ]]; then
    echo "all up to date"
  else
    echo "newer upstream available (see above)"
  fi
}


edit_pkgbuild() {
  python3 - "$@" <<'PY'
import re, sys
d, kind, pkgver, pkgrel, sha = sys.argv[1:6]
commit = sys.argv[6] if len(sys.argv) > 6 else ""
tag = sys.argv[7] if len(sys.argv) > 7 else ""
pin = sys.argv[8] if len(sys.argv) > 8 else ""
path = f"{d}/PKGBUILD"
text = open(path).read()

def sub(pattern, repl, what, count=1, flags=0):
    global text
    text, n = re.subn(pattern, repl, text, count=count, flags=flags)
    if n != count:
        sys.exit(f"{kind}: pattern not found: {what}")

sub(r"^pkgver=.*$", f"pkgver={pkgver}", "pkgver", flags=re.M)
sub(r"^pkgrel=.*$", f"pkgrel={pkgrel}", "pkgrel", flags=re.M)
if kind == "radiance":
    m = re.search(r"sha256sums=\((.*?)\)", text, re.S)
    if not m:
        sys.exit("radiance: sha256sums not found")
    first = re.search(r"[0-9a-f]{64}", m.group(1))
    if not first:
        sys.exit("radiance: first sha256sum not found")
    text = text[:m.start(1) + first.start()] + sha + text[m.start(1) + first.end():]
elif kind in ("opencast", "ktq"):
    if commit:
        sub(r"^_commit=.*$", f"_commit={commit}", "_commit", flags=re.M)
    if kind == "ktq" and tag:
        sub(r"^_tag=.*$", f"_tag={tag}", "_tag", flags=re.M)
    if pin:
        text, n = re.subn(r"radiance-inference=[0-9]+\.[0-9]+\.[0-9]+",
                          f"radiance-inference={pin}", text)
        if n < 2:
            sys.exit(f"{kind}: expected at least 2 pins, replaced {n}")
    m = re.search(r"sha256sums=\((.*?)\)", text, re.S)
    if not m:
        sys.exit(f"{kind}: sha256sums not found")
    first = re.search(r"[0-9a-f]{64}", m.group(1))
    if not first:
        sys.exit(f"{kind}: first sha256sum not found")
    text = text[:m.start(1) + first.start()] + sha + text[m.start(1) + first.end():]
open(path, "w").write(text)
PY
}

set_config() {
  python3 - "$CONFIG" "$1" "$2" <<'PY'
import re, sys
path, key, value = sys.argv[1:4]
text = open(path).read()
new, n = re.subn(rf"^{re.escape(key)}=.*$", f'{key}="{value}"', text, flags=re.M)
if n != 1:
    sys.exit(f"config key not found: {key}")
open(path, "w").write(new)
PY
}


apply_recipes() {
  validate_version radiance "$D_RADIANCE_VERSION"
  validate_version opencast "$D_OPENCAST_VERSION"
  validate_version ktq "$D_KTQ_PKGVER"
  # KTQ_PKGVER must be derived from KTQ_TAG, and the tag's radiance
  # version must match the desired radiance version.
  local ktq_expected
  ktq_expected="$(python3 - "$D_KTQ_TAG" "$D_RADIANCE_VERSION" <<'PY' || die "KTQ_TAG '$D_KTQ_TAG' does not match radiance $D_RADIANCE_VERSION"
import re, sys
m = re.fullmatch(r"ktq-(\d+\.\d+\.\d+)-r(\d+\.\d+\.\d+)", sys.argv[1])
if not m or m.group(1) != sys.argv[2]:
    sys.exit(1)
print(f"{m.group(1)}.r{m.group(2)}")
PY
)"
  [[ "$ktq_expected" == "$D_KTQ_PKGVER" ]] \
    || die "KTQ_PKGVER '$D_KTQ_PKGVER' does not match KTQ_TAG '$D_KTQ_TAG' (expected '$ktq_expected')"
  # Refuse downgrades against the current PKGBUILDs before any download.
  local old_r_ver old_o_ver old_o_rel old_o_commit old_o_pin
  local old_k_ver old_k_rel old_k_tag old_k_commit old_k_pin
  old_r_ver="$(pkgbuild_value "$RADIANCE_DIR" pkgver)"
  old_o_ver="$(pkgbuild_value "$OPENCAST_DIR" pkgver)"; old_o_rel="$(pkgbuild_value "$OPENCAST_DIR" pkgrel)"
  old_o_commit="$(pkgbuild_value "$OPENCAST_DIR" _commit)"; old_o_pin="$(pkgbuild_pin "$OPENCAST_DIR")"
  old_k_ver="$(pkgbuild_value "$KTQ_DIR" pkgver)"; old_k_rel="$(pkgbuild_value "$KTQ_DIR" pkgrel)"
  old_k_tag="$(pkgbuild_value "$KTQ_DIR" _tag)"; old_k_commit="$(pkgbuild_value "$KTQ_DIR" _commit)"
  old_k_pin="$(pkgbuild_pin "$KTQ_DIR")"
  is_older radiance "$D_RADIANCE_VERSION" "$old_r_ver" && die "radiance downgrade refused: $D_RADIANCE_VERSION < $old_r_ver"
  is_older opencast "$D_OPENCAST_VERSION" "$old_o_ver" && die "opencast downgrade refused: $D_OPENCAST_VERSION < $old_o_ver"
  is_older ktq "$D_KTQ_PKGVER" "$old_k_ver" && die "ktq downgrade refused: $D_KTQ_PKGVER < $old_k_ver"
  is_older radiance "$D_RADIANCE_VERSION" "$old_o_pin" && die "radiance pin downgrade refused: $D_RADIANCE_VERSION < $old_o_pin"
  is_older radiance "$D_RADIANCE_VERSION" "$old_k_pin" && die "radiance pin downgrade refused: $D_RADIANCE_VERSION < $old_k_pin"

  local rad_url="https://codeberg.org/StillDeadcode/radiance/archive/${D_RADIANCE_TAG}.tar.gz"
  [[ -n "${D_RADIANCE_URL:-}" ]] && rad_url="$D_RADIANCE_URL"
  local oc_url="https://github.com/Code000-211/RadianceOpenCast/archive/${D_OPENCAST_COMMIT}.tar.gz"
  local ktq_url="https://git.stilldeadco.de/ktquant/radiance-ktq/archive/${D_KTQ_TAG}.tar.gz"

  download "$rad_url" "$WORK/radiance.tar.gz" || die "download failed: $rad_url"
  download "$oc_url" "$WORK/opencast.tar.gz" || die "download failed: $oc_url"
  download "$ktq_url" "$WORK/ktq.tar.gz" || die "download failed: $ktq_url"

  # Same version/tag/commit as config but a different archive: drift, fail closed.
  if [[ "$D_RADIANCE_TAG" == "$RADIANCE_TAG" && "$D_RADIANCE_COMMIT" == "$RADIANCE_COMMIT" ]]; then
    [[ "$(sha256_of "$WORK/radiance.tar.gz")" == "$RADIANCE_SHA256" ]] \
      || die "radiance $D_RADIANCE_TAG checksum drift (review required)"
  fi
  if [[ "$D_OPENCAST_TAG" == "$OPENCAST_TAG" && "$D_OPENCAST_COMMIT" == "$OPENCAST_COMMIT" ]]; then
    [[ "$(sha256_of "$WORK/opencast.tar.gz")" == "$OPENCAST_SHA256" ]] \
      || die "opencast $D_OPENCAST_TAG checksum drift (review required)"
  fi
  if [[ "$D_KTQ_TAG" == "$KTQ_TAG" && "$D_KTQ_COMMIT" == "$KTQ_COMMIT" ]]; then
    [[ "$(sha256_of "$WORK/ktq.tar.gz")" == "$KTQ_SHA256" ]] \
      || die "ktq $D_KTQ_TAG checksum drift (review required)"
  fi
  [[ "$D_RADIANCE_VERSION" == "$RADIANCE_VERSION" && "$D_RADIANCE_COMMIT" != "$RADIANCE_COMMIT" ]] \
    && die "radiance tag $D_RADIANCE_TAG moved (review required)"
  [[ "$D_OPENCAST_VERSION" == "$OPENCAST_VERSION" && "$D_OPENCAST_COMMIT" != "$OPENCAST_COMMIT" ]] \
    && die "opencast tag $D_OPENCAST_TAG moved (review required)"
  [[ "$D_KTQ_PKGVER" == "$KTQ_PKGVER" && "$D_KTQ_COMMIT" != "$KTQ_COMMIT" ]] \
    && die "ktq tag $D_KTQ_TAG moved (review required)"

  D_RADIANCE_SHA256="$(sha256_of "$WORK/radiance.tar.gz")"
  D_OPENCAST_SHA256="$(sha256_of "$WORK/opencast.tar.gz")"
  D_KTQ_SHA256="$(sha256_of "$WORK/ktq.tar.gz")"

  mkdir -p "$WORK/probe-radiance" "$WORK/probe-opencast" "$WORK/probe-ktq"
  local top
  top="$(extract_probe_files "$WORK/radiance.tar.gz" "$WORK/probe-radiance")"
  [[ "$(project_version "$WORK/probe-radiance/$top/CMakeLists.txt")" == "$D_RADIANCE_VERSION" ]] \
    || die "radiance archive declares a different project version"
  local probed
  probed="$(probe_abi_layout "$WORK/probe-radiance/$top/abi")" \
    || die "ABI probe failed: $WORK/probe-radiance/$top/abi"
  D_RADIANCE_ABI="${probed%% *}"; D_RADIANCE_LAYOUT="${probed##* }"
  if [[ "$D_RADIANCE_VERSION" == "$RADIANCE_VERSION" ]]; then
    [[ "$D_RADIANCE_ABI" == "$RADIANCE_ABI" && "$D_RADIANCE_LAYOUT" == "$RADIANCE_LAYOUT" ]] \
      || die "radiance ABI/layout probe mismatch for $D_RADIANCE_VERSION"
  fi
  top="$(extract_probe_files "$WORK/opencast.tar.gz" "$WORK/probe-opencast")"
  [[ "$(project_version "$WORK/probe-opencast/$top/CMakeLists.txt")" == "$D_OPENCAST_VERSION" ]] \
    || die "opencast archive declares a different project version"
  top="$(extract_probe_files "$WORK/ktq.tar.gz" "$WORK/probe-ktq")"
  [[ "$top" == "radiance-ktq" ]] || die "ktq archive top dir is $top, expected radiance-ktq"
  grep -q "Radiance v${D_RADIANCE_VERSION}" "$WORK/probe-ktq/$top/CMakeLists.txt" \
    || die "ktq archive does not declare Radiance v$D_RADIANCE_VERSION"
  grep -q "plugin ABI ${D_RADIANCE_ABI}" "$WORK/probe-ktq/$top/CMakeLists.txt" \
    || die "ktq archive does not declare plugin ABI $D_RADIANCE_ABI"

  # Pkgrel comes from the current PKGBUILDs: a new version resets it,
  # a pin-only change increments it, otherwise it is kept.
  if [[ "$D_RADIANCE_VERSION" != "$old_r_ver" ]]; then D_RADIANCE_PKGREL=1
  else D_RADIANCE_PKGREL="$(pkgbuild_value "$RADIANCE_DIR" pkgrel)"; fi

  if [[ "$D_OPENCAST_VERSION" != "$old_o_ver" ]]; then D_OPENCAST_PKGREL=1
  elif [[ "$D_OPENCAST_COMMIT" != "$old_o_commit" ]]; then die "opencast commit changed without a version change (review required)"
  elif [[ "$D_RADIANCE_VERSION" != "$old_o_pin" ]]; then D_OPENCAST_PKGREL=$((old_o_rel + 1))
  else D_OPENCAST_PKGREL="$old_o_rel"; fi

  if [[ "$D_KTQ_PKGVER" != "$old_k_ver" ]]; then D_KTQ_PKGREL=1
  elif [[ "$D_KTQ_TAG" != "$old_k_tag" || "$D_KTQ_COMMIT" != "$old_k_commit" ]]; then die "ktq tag/commit changed without a pkgver change (review required)"
  elif [[ "$D_RADIANCE_VERSION" != "$old_k_pin" ]]; then D_KTQ_PKGREL=$((old_k_rel + 1))
  else D_KTQ_PKGREL="$old_k_rel"; fi

  # Stage edits (.SRCINFO may not exist yet for a new repo).
  mkdir -p "$WORK/backup/radiance" "$WORK/backup/opencast" "$WORK/backup/ktq"
  cp -f "$RADIANCE_DIR/PKGBUILD" "$WORK/backup/radiance/"
  if [[ -f "$RADIANCE_DIR/.SRCINFO" ]]; then cp -f "$RADIANCE_DIR/.SRCINFO" "$WORK/backup/radiance/"; else touch "$WORK/backup/radiance/.SRCINFO.absent"; fi
  cp -f "$OPENCAST_DIR/PKGBUILD" "$WORK/backup/opencast/"
  if [[ -f "$OPENCAST_DIR/.SRCINFO" ]]; then cp -f "$OPENCAST_DIR/.SRCINFO" "$WORK/backup/opencast/"; else touch "$WORK/backup/opencast/.SRCINFO.absent"; fi
  cp -f "$KTQ_DIR/PKGBUILD" "$WORK/backup/ktq/"
  if [[ -f "$KTQ_DIR/.SRCINFO" ]]; then cp -f "$KTQ_DIR/.SRCINFO" "$WORK/backup/ktq/"; else touch "$WORK/backup/ktq/.SRCINFO.absent"; fi
  cp -f "$CONFIG" "$WORK/backup/update.conf"
  RESTORE=1

  edit_pkgbuild "$RADIANCE_DIR" radiance "$D_RADIANCE_VERSION" "$D_RADIANCE_PKGREL" "$D_RADIANCE_SHA256"
  edit_pkgbuild "$OPENCAST_DIR" opencast "$D_OPENCAST_VERSION" "$D_OPENCAST_PKGREL" "$D_OPENCAST_SHA256" "$D_OPENCAST_COMMIT" "" "$D_RADIANCE_VERSION"
  edit_pkgbuild "$KTQ_DIR" ktq "$D_KTQ_PKGVER" "$D_KTQ_PKGREL" "$D_KTQ_SHA256" "$D_KTQ_COMMIT" "$D_KTQ_TAG" "$D_RADIANCE_VERSION"

  local d
  for d in "$RADIANCE_DIR" "$OPENCAST_DIR" "$KTQ_DIR"; do
    bash -n "$d/PKGBUILD"
    (cd "$d" && makepkg --printsrcinfo > .SRCINFO.tmp && mv .SRCINFO.tmp .SRCINFO)
  done
  [[ "$(pkgbuild_pin "$OPENCAST_DIR")" == "$D_RADIANCE_VERSION" ]] || die "opencast pin not updated"
  [[ "$(pkgbuild_pin "$KTQ_DIR")" == "$D_RADIANCE_VERSION" ]] || die "ktq pin not updated"

  set_config RADIANCE_VERSION "$D_RADIANCE_VERSION"
  set_config RADIANCE_TAG "$D_RADIANCE_TAG"
  set_config RADIANCE_COMMIT "$D_RADIANCE_COMMIT"
  set_config RADIANCE_SHA256 "$D_RADIANCE_SHA256"
  set_config RADIANCE_ABI "$D_RADIANCE_ABI"
  set_config RADIANCE_LAYOUT "$D_RADIANCE_LAYOUT"
  set_config OPENCAST_VERSION "$D_OPENCAST_VERSION"
  set_config OPENCAST_TAG "$D_OPENCAST_TAG"
  set_config OPENCAST_COMMIT "$D_OPENCAST_COMMIT"
  set_config OPENCAST_SHA256 "$D_OPENCAST_SHA256"
  set_config KTQ_TAG "$D_KTQ_TAG"
  set_config KTQ_COMMIT "$D_KTQ_COMMIT"
  set_config KTQ_PKGVER "$D_KTQ_PKGVER"
  set_config KTQ_SHA256 "$D_KTQ_SHA256"
}


find_artifact() {
  local f="$1/$2-$3-$4-x86_64.pkg.tar.zst"
  if [[ ! -f "$f" ]]; then
    echo "update.sh: missing artifact: $f" >&2
    return 1
  fi
  printf '%s\n' "$f"
}

probe_plugin_so() {
  local require_hip="${2:-1}"
  # opencast_tap forwards rad_plugin_abi_version() to its wrapped
  # libr4d_nemochonk.so when one loads, so probing it against the host's
  # installed wrapped library would test the host, not this artifact.
  # Point it at a missing path so the probe exercises the tap's own
  # compiled-in RAD_ABI_VERSION/layout fallback; a wrong-ABI build
  # still fails here, since the fallback returns the build's constants.
  local probe_env=()
  [[ "$(basename "$1")" == "opencast_tap.so" ]] && probe_env=(OPENCAST_REAL_NEMO_SO=/definitely/missing/libr4d_nemochonk.so)
  # dlopen first; architecture plugins need engine symbols at load, so fall
  # back to reading the constant returns from the disassembly.
  env "${probe_env[@]}" python3 - "$1" "$D_RADIANCE_ABI" "$D_RADIANCE_LAYOUT" <<'PY'
import ctypes, os, re, subprocess, sys
path, abi, layout = sys.argv[1], int(sys.argv[2]), int(sys.argv[3], 16)
try:
    lib = ctypes.CDLL(path, mode=os.RTLD_LAZY)
    lib.rad_plugin_abi_version.restype = ctypes.c_uint
    lib.rad_plugin_abi_layout.restype = ctypes.c_uint64
    if lib.rad_plugin_abi_version() == abi and lib.rad_plugin_abi_layout() == layout:
        sys.exit(0)
    sys.exit(f"{path}: ABI/layout mismatch")
except SystemExit:
    raise
except Exception:
    pass
out = subprocess.check_output(["nm", "-D", "--defined-only", path], text=True)
addrs = {}
for line in out.splitlines():
    parts = line.split()
    if len(parts) == 3 and parts[2] in ("rad_plugin_abi_version", "rad_plugin_abi_layout"):
        addrs[parts[2]] = int(parts[0], 16)
if len(addrs) != 2:
    sys.exit(f"{path}: ABI symbols missing")
for name, want in (("rad_plugin_abi_version", abi), ("rad_plugin_abi_layout", layout)):
    d = subprocess.check_output(
        ["objdump", "-d", f"--start-address={addrs[name]}", f"--stop-address={addrs[name] + 16}", path],
        text=True)
    m = re.search(r"mov(?:abs)?\s+\$(0x[0-9a-f]+),%[er]?ax", d)
    if not m or int(m.group(1), 16) != want:
        sys.exit(f"{path}: {name} constant mismatch")
PY
  (( require_hip )) || return 0
  local readelf_out strings_out
  readelf_out="$(llvm-readelf -S "$1")" || die "$1: llvm-readelf failed"
  grep -q '\.hip_fatbin' <<<"$readelf_out" || die "$1: no HIP fatbin"
  strings_out="$(strings "$1")" || die "$1: strings failed"
  grep -q "$GPU_TARGETS" <<<"$strings_out" || die "$1: no $GPU_TARGETS code object"
}

verify_artifact() {
  local artifact="$1" home="$2" count="$3"
  local dir="$WORK/verify-$(basename "$artifact" .pkg.tar.zst)"
  mkdir -p "$dir"
  local manifest
  manifest="$(bsdtar -tf "$artifact")" || die "$artifact: bsdtar list failed"
  grep -q '/tmp/' <<<"$manifest" && die "$artifact: /tmp path in manifest"
  bsdtar -xf "$artifact" -C "$dir"
  local found=0 so hip
  while IFS= read -r so; do
    # Only kernel plugins carry HIP fatbins; architectures/quantizers are host-only.
    hip=0; [[ "$so" == */kernels/* ]] && hip=1
    probe_plugin_so "$dir/$so" "$hip"
    found=$((found + 1))
  done < <(cd "$dir" && find "$home" -name '*.so' -type f | sort)
  [[ "$found" -eq "$count" ]] || die "$artifact: expected $count .so under $home, found $found"
}

build_all() {
  (( NO_BUILD )) && { echo "update.sh: --no-build, skipping build"; return; }

  local engine_artifact
  if (( REUSE_ENGINE )) && [[ -f "$RADIANCE_DIR/radiance-inference-$D_RADIANCE_VERSION-$D_RADIANCE_PKGREL-x86_64.pkg.tar.zst" ]]; then
    echo "update.sh: reusing engine artifact $D_RADIANCE_VERSION-$D_RADIANCE_PKGREL"
  else
    # The engine PKGBUILD reads RAD_GPU_TARGETS verbatim from the environment.
    (export RAD_GPU_TARGETS="$GPU_TARGETS"
     cd "$RADIANCE_DIR" && makepkg -Cdf --noconfirm)
  fi
  engine_artifact="$(find_artifact "$RADIANCE_DIR" radiance-inference "$D_RADIANCE_VERSION" "$D_RADIANCE_PKGREL")" \
    || die "missing artifact: radiance-inference $D_RADIANCE_VERSION-$D_RADIANCE_PKGREL"

  local sdk="$WORK/sdk"
  mkdir -p "$sdk"
  bsdtar -xf "$engine_artifact" -C "$sdk" usr/lib/cmake/radiance usr/include/radiance
  local probed
  probed="$(probe_abi_layout "$sdk/usr/include/radiance")" \
    || die "ABI probe failed: $sdk/usr/include/radiance"
  [[ "${probed%% *}" == "$D_RADIANCE_ABI" && "${probed##* }" == "$D_RADIANCE_LAYOUT" ]] \
    || die "extracted SDK ABI/layout mismatch: $probed"

  local oc_artifact ktq_artifact
  (export RADIANCE_DIR_OVERRIDE="$sdk/usr/lib/cmake/radiance" RAD_GPU_TARGETS="$GPU_TARGETS"
   cd "$OPENCAST_DIR" && makepkg -Cdf --noconfirm)
  oc_artifact="$(find_artifact "$OPENCAST_DIR" radiance-inference-opencast "$D_OPENCAST_VERSION" "$D_OPENCAST_PKGREL")" \
    || die "missing artifact: radiance-inference-opencast $D_OPENCAST_VERSION-$D_OPENCAST_PKGREL"
  verify_artifact "$oc_artifact" usr/share/radiance/kernels 2
  local pkginfo manifest
  pkginfo="$(bsdtar -xOf "$oc_artifact" .PKGINFO)" || die "opencast .PKGINFO unreadable"
  grep -q "radiance-inference=$D_RADIANCE_VERSION" <<<"$pkginfo" \
    || die "opencast .PKGINFO pin mismatch"

  (export RADIANCE_DIR_OVERRIDE="$sdk/usr/lib/cmake/radiance" RAD_GPU_TARGETS="$GPU_TARGETS"
   cd "$KTQ_DIR" && makepkg -Cdf --noconfirm)
  ktq_artifact="$(find_artifact "$KTQ_DIR" radiance-inference-ktq "$D_KTQ_PKGVER" "$D_KTQ_PKGREL")" \
    || die "missing artifact: radiance-inference-ktq $D_KTQ_PKGVER-$D_KTQ_PKGREL"
  verify_artifact "$ktq_artifact" usr/share/radiance-ktq 22
  pkginfo="$(bsdtar -xOf "$ktq_artifact" .PKGINFO)" || die "ktq .PKGINFO unreadable"
  grep -q "radiance-inference=$D_RADIANCE_VERSION" <<<"$pkginfo" \
    || die "ktq .PKGINFO pin mismatch"
  manifest="$(bsdtar -tf "$ktq_artifact")" || die "ktq manifest unreadable"
  grep -q 'usr/share/licenses/radiance-inference-ktq/LICENSE$' <<<"$manifest" \
    || die "ktq artifact missing LICENSE"
  echo "update.sh: built $engine_artifact, $oc_artifact, $ktq_artifact"
}


if [[ "$MODE" == "check" ]]; then
  validate_config_versions
  detect_all
  validate_version radiance "$DET_RADIANCE_VERSION"
  validate_version opencast "$DET_OPENCAST_VERSION"
  validate_version ktq "$DET_KTQ_PKGVER"
  check_drift radiance
  check_drift opencast
  check_drift ktq
  report_check
  exit 0
fi

if [[ "$MODE" == "auto" ]]; then
  validate_config_versions
  detect_all
  validate_version radiance "$DET_RADIANCE_VERSION"
  validate_version opencast "$DET_OPENCAST_VERSION"
  validate_version ktq "$DET_KTQ_PKGVER"
  check_drift radiance
  check_drift opencast
  check_drift ktq
  report_check
  # Never silently downgrade: detected upstream must not be older than
  # the configured version. apply_recipes re-checks against the PKGBUILDs.
  is_older radiance "$DET_RADIANCE_VERSION" "$RADIANCE_VERSION" && die "radiance downgrade refused: detected $DET_RADIANCE_VERSION < configured $RADIANCE_VERSION"
  is_older opencast "$DET_OPENCAST_VERSION" "$OPENCAST_VERSION" && die "opencast downgrade refused: detected $DET_OPENCAST_VERSION < configured $OPENCAST_VERSION"
  is_older ktq "$DET_KTQ_PKGVER" "$KTQ_PKGVER" && die "ktq downgrade refused: detected $DET_KTQ_PKGVER < configured $KTQ_PKGVER"
  D_RADIANCE_VERSION="$DET_RADIANCE_VERSION"; D_RADIANCE_TAG="$DET_RADIANCE_TAG"
  D_RADIANCE_COMMIT="$DET_RADIANCE_COMMIT"; D_RADIANCE_URL="$DET_RADIANCE_URL"
  D_RADIANCE_ABI="$RADIANCE_ABI"; D_RADIANCE_LAYOUT="$RADIANCE_LAYOUT"
  D_OPENCAST_VERSION="$DET_OPENCAST_VERSION"; D_OPENCAST_TAG="$DET_OPENCAST_TAG"
  D_OPENCAST_COMMIT="$DET_OPENCAST_COMMIT"
  D_KTQ_TAG="$DET_KTQ_TAG"; D_KTQ_COMMIT="$DET_KTQ_COMMIT"
  D_KTQ_PKGVER="$DET_KTQ_PKGVER"
else
  D_RADIANCE_VERSION="$RADIANCE_VERSION"; D_RADIANCE_TAG="$RADIANCE_TAG"
  D_RADIANCE_COMMIT="$RADIANCE_COMMIT"; D_RADIANCE_URL=""
  D_RADIANCE_ABI="$RADIANCE_ABI"; D_RADIANCE_LAYOUT="$RADIANCE_LAYOUT"
  D_OPENCAST_VERSION="$OPENCAST_VERSION"; D_OPENCAST_TAG="$OPENCAST_TAG"
  D_OPENCAST_COMMIT="$OPENCAST_COMMIT"
  D_KTQ_TAG="$KTQ_TAG"; D_KTQ_COMMIT="$KTQ_COMMIT"
  D_KTQ_PKGVER="$KTQ_PKGVER"
fi

apply_recipes
build_all
RESTORE=0
echo "update.sh: done"