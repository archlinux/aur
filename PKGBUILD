# Maintainer: Alex Potapenko <opotapenko@gmail.com>

pkgname=strata-engine-bin
pkgver=0.2.40
pkgrel=1
_control=0.1.92     # the Terminal (strata-control) of release 0.2.40, from install-manifest.txt
pkgdesc='Run large MoE models (Qwen3.8-Flash-Next, Qwen4-35B-A3B, Hy4-Flash, ...) on consumer NVIDIA GPUs plus system RAM, with a local OpenAI/Anthropic-compatible API (official CUDA 13 binaries)'
arch=('x86_64')
url='https://github.com/Niko1221/Strata'
# Strata is MIT. The engine packages carry NVIDIA's CUDA runtime (libcudart, libcublas) under the CUDA EULA and,
# for strata-inkling, GCC's libgomp (GPL-3 with the runtime exception). Every model you download has its own license.
license=('MIT' 'LicenseRef-NVIDIA-CUDA' 'GPL-3.0-or-later WITH GCC-exception-3.1')
# The Terminal brings its own CPython 3.12 and Python packages; the engines bring their CUDA libraries.
depends=(
  'nvidia-utils>=580.65'   # driver: the CUDA 13 engines want 580.65 or newer (min_driver in the feed)
  'glibc'
  'gcc-libs'
)
optdepends=(
  'nodejs: run npx-based MCP servers from the web chat'
)
provides=('strata-engine')
conflicts=('strata-engine' 'strata-engine-git')
# The engine folders are checked file by file against the sha256 in their engine-component.json (and the shape
# engines' manifests are signed): makepkg must not strip, nor add debug info, or Strata refuses them.
options=('!strip' '!debug')

# Release assets. The update feed of 0.2.40 (strata-feed.json) still points at the engine builds of earlier
# releases where nothing newer was built, so the URLs below name several tags. Hashes are the feed's.
_dl="$url/releases/download"
_terminal="strata-control-$_control-linux-x86_64.tar.gz"
# name in the feed : shape (or "engine" for the main engine) : version : release tag : file
_engines=(
  "engine:0.1.91:v0.2.39:strata-engine-0.1.91-linux-x86_64-cuda-cuda13.tar.gz"
  "q4_lite:0.1.89:v0.2.37:strata-q4-lite-0.1.89-linux-x86_64-cuda-cuda13.tar.gz"
  "hy4:0.1.83:v0.2.33:strata-hy4-0.1.83-linux-x86_64-cuda-cuda13.tar.gz"
  "inkling2:0.1.83:v0.2.33:strata-inkling-0.1.83-linux-x86_64-cuda-cuda13.tar.gz"
  "ling32:0.1.83:v0.2.33:strata-ling32-0.1.83-linux-x86_64-cuda-cuda13.tar.gz"
  "nemochonk:0.1.91:v0.2.39:strata-nemochonk-0.1.91-linux-x86_64-cuda-cuda13.tar.gz"
  "glimmer:0.1.91:v0.2.39:strata-glimmer-0.1.91-linux-x86_64-cuda-cuda13.tar.gz"
  "dsv41:0.1.91:v0.2.39:strata-dsv41-0.1.91-linux-x86_64-cuda-cuda13.tar.gz"
)
source=("$_dl/v$pkgver/$_terminal")
for _e in "${_engines[@]}"; do
  IFS=: read -r _s _v _tag _file <<< "$_e"
  source+=("$_dl/$_tag/$_file")
done
unset _e _s _v _tag _file
source+=("LICENSE-$pkgver::https://raw.githubusercontent.com/Niko1221/Strata/v$pkgver/LICENSE")
# The tarballs have no top folder (each holds its own BUILD.json, engine-component.json and libraries):
# package() unpacks each one into its own folder.
noextract=("${source[@]##*/}")
sha256sums=('bf4d707dd44727da0789d29b1146a1c6cbb96d2cb8ae969b940d916c6e0277c5'
            'c574d0f840e241a89da5346752713d274e289d75e2a352b64669b29369a4c3f4'
            'f047c8529385eecd36a1b8707513f7ca0d3df1b1d94407f9f09bbeb07f1f8c0e'
            '70564e0ed272ac68e3ca3a84fc15c0e9c47e85fed957982f47851547893b647e'
            'd2122af7192c21bc59660f2582f84bfb0232dca13b22f5d19103661e88e54e3a'
            '1651e35c220a65a66128c80ea9a659bf7778bdbd1640b1a132ac6f414182c110'
            '0da1db8bc1d1879efe169d16ce7e6f43b469a5e4a9a28e8d700e1529ad23c278'
            '5ef75ca11d6f90d099f4cc484715c41dfce8b8d451cf0ce9556dbdc5bbbcbb59'
            'a54a7fe032dd86d9faff6cdfa8b5d3c32bd3a59d6713b7fc094d4fc9cb94cb68'
            '949b9b0aada7476006469e58ee4ffb0e0f68c2d9137e90a356757b61a09d37f0')

package() {
  local _lib="$pkgdir/usr/lib/strata-bin"
  install -d "$_lib/terminal" "$_lib/components" "$pkgdir/usr/bin"

  # --- the Terminal (Control): bin/strata, strata.py, serve/, setup.py and a private CPython ---------------------
  bsdtar -xf "$srcdir/$_terminal" -C "$_lib/terminal" --no-same-owner
  [[ -f $_lib/terminal/bin/strata ]] || { error "$_terminal has no bin/strata"; return 1; }
  # Byte-compile once here: under /usr the Terminal cannot write __pycache__ itself.
  # -f: the interpreter's own start-up imports would otherwise leave .pyc files that name $pkgdir.
  PYTHONDONTWRITEBYTECODE=1 "$_lib/terminal/python/bin/python3" -m compileall -q -f -j0 \
    -s "$_lib/terminal" -p /usr/lib/strata-bin/terminal \
    -x '/python/lib/python3\.[0-9]+/(test|idlelib|lib2to3)/' "$_lib/terminal" >/dev/null || true

  # --- the engine packages, in the component folder layout Strata itself installs them in --------------------------
  # <components>/engine/<version>-linux-x86_64-cuda-cuda13/ and <components>/shapes/<shape>/engine/<same>/
  # (strata_control/updater.py folder_name). The launcher links these folders into the per-user components folder.
  local _e _s _v _tag _file _dest
  for _e in "${_engines[@]}"; do
    IFS=: read -r _s _v _tag _file <<< "$_e"
    if [[ $_s == engine ]]; then
      _dest="$_lib/components/engine/$_v-linux-x86_64-cuda-cuda13"
    else
      _dest="$_lib/components/shapes/$_s/engine/$_v-linux-x86_64-cuda-cuda13"
    fi
    install -d "$_dest"
    bsdtar -xf "$srcdir/$_file" -C "$_dest" --no-same-owner
    [[ -f $_dest/engine-component.json ]] || { error "$_file has no engine-component.json"; return 1; }
    if [[ -d $_dest/licenses ]]; then
      install -d "$pkgdir/usr/share/licenses/$pkgname/$_s"
      cp -a "$_dest/licenses/." "$pkgdir/usr/share/licenses/$pkgname/$_s/"
    fi
  done

  # Check every engine folder the way Strata does before it starts one (all files present, sha256 as in the
  # manifest), so a broken download or a changed tarball stops the build instead of the first start.
  PYTHONDONTWRITEBYTECODE=1 "$_lib/terminal/python/bin/python3" -I - "$_lib/terminal" "$_lib/components" <<'PYEOF'
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from strata_control import engine_component as ec
root = Path(sys.argv[2])
folders = sorted(root.glob("engine/*")) + sorted(root.glob("shapes/*/engine/*"))
for folder in folders:
    m = ec.read_manifest_any(folder)
    ec.verify(m, full=True)
    print(f"  verified {folder.relative_to(root)}: {m.id} {m.version} ({ec.verify_signature(m)})")
if not folders:
    sys.exit("no engine folders")
PYEOF

  # --- launcher ----------------------------------------------------------------------------------------------------
  # The release's own installer (install.sh) unpacks the Terminal into the user's folder and engines are downloaded
  # into <components> on first start. Here both come from pacman: the launcher links the packaged engine folders into
  # the per-user components folder (so Strata finds them as installed, and `strata update` can still put a newer one
  # beside them) and runs the packaged Terminal.
  cat > "$pkgdir/usr/bin/strata" <<'EOF'
#!/bin/sh
# Launcher for the strata-engine-bin package: every option is upstream's (`strata --help`, `strata launch --help`).
#   strata launch --plan --family qwen4      what a setup would do, nothing is changed
#   strata launch                            set up a model (first run) or start it
# Models, configs and logs live in ${XDG_DATA_HOME:-~/.local/share}/strata (STRATA_COMPONENTS_DIR moves the engines).
set -eu
lib=/usr/lib/strata-bin
comp="${STRATA_COMPONENTS_DIR:-${XDG_DATA_HOME:-$HOME/.local/share}/strata/components}"
stamp="$(cat "$lib/PKG_VERSION")"

if [ "$(cat "$comp/.strata-engine-bin" 2>/dev/null)" != "$stamp" ]; then
  mkdir -p "$comp/engine"
  # links from an earlier version of this package, or dangling ones left by strata-engine-git
  for d in "$comp/engine" "$comp"/shapes/*/engine; do
    [ -d "$d" ] || continue
    find "$d" -maxdepth 1 -type l \( -lname "$lib/*" -o -xtype l \) -delete
  done
  for src in "$lib"/components/engine/* "$lib"/components/shapes/*/engine/*; do
    [ -d "$src" ] || continue
    rel=${src#"$lib/components/"}
    dst="$comp/$rel"
    if [ -e "$dst" ] && [ ! -L "$dst" ]; then
      continue   # Strata downloaded the same version itself: keep that one
    fi
    mkdir -p "$(dirname "$dst")"
    ln -sfn "$src" "$dst"
  done
  echo "$stamp" > "$comp/.strata-engine-bin"
fi

export PYTHONDONTWRITEBYTECODE=1
exec "$lib/terminal/bin/strata" "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/strata"
  echo "$pkgver-$pkgrel" > "$_lib/PKG_VERSION"

  # --- licenses and docs ---------------------------------------------------------------------------------------------
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -d "$pkgdir/usr/share/doc/$pkgname"
  cp -a "$_lib/terminal/docs/." "$pkgdir/usr/share/doc/$pkgname/"
  [[ -f $_lib/terminal/README.txt ]] && install -Dm644 "$_lib/terminal/README.txt" "$pkgdir/usr/share/doc/$pkgname/README.txt"
}
