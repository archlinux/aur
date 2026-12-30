# Maintainer: Ravel Contributors <https://ravelbrowser.com>
#
# Builds Ravel and its pinned upstream Ladybird engine from source. The engine is built with
# upstream's own Linux flow (Meta/ladybird.py + vcpkg), which downloads pinned third-party
# sources while building, so build() needs network access. The engine is installed privately
# under /usr/lib/ravel/ladybird and does not conflict with an Arch `ladybird` package.
#
# In-tree test build:
#   cd packaging/aur/ravel-browser
#   RAVEL_GIT_URL="file://$(realpath ../../..)" RAVEL_GIT_REV="$(git rev-parse HEAD)" makepkg -si
# Published AUR build defaults to https://github.com/TheAirick/ravel.git at a fixed commit.

pkgname=ravel-browser
_release_ver=0.1.0-nightly.16
pkgver=0.1.0nightly.16
pkgrel=1
# Must equal "rev" in pins/ladybird.json and pins/content-blocker-lists.json for this Ravel release.
_ladybird_rev=ef58971aa5f22669abfd178a22b1c19b9b104ce8
_easylist_rev=63b9d3c5f4cdd59e26d76815da7adb9902d7e2e1
_ravel_git="${RAVEL_GIT_URL:-https://github.com/TheAirick/ravel.git}"
_ravel_rev=ba0f6487d3948d1602e8b908cbbb41b7ca419d5a
_ravel_rev=${RAVEL_GIT_REV:-$_ravel_rev}
_engine_prefix=/usr/lib/ravel/ladybird
pkgdesc="Web browser composed for Linux, built on the independent Ladybird engine"
arch=('x86_64' 'aarch64')
url="https://ravelbrowser.com"
license=('BSD-2-Clause' 'OFL-1.1' 'ISC' 'MIT' 'GPL-3.0-or-later' 'CC-BY-SA-3.0')
# Both Ravel and the unrelated GNOME viewer (AUR ravel-bin / ravel-git, which provide ravel)
# install /usr/bin/ravel, as did Ravel's own earlier manual/source packages named ravel.
conflicts=('ravel-browser-bin' 'ravel')
depends=(
  'fontconfig'
  'hicolor-icon-theme'
  'libdrm'
  'libgl'
  'libpipewire'
  'libpulse'
  'libva'
  'libxkbcommon'
  'openssl'
  'sqlite'
  'qt6-base'
  'qt6-declarative'
  'qt6-svg'
  'qt6-wayland'
  'ttf-liberation'
  'vulkan-icd-loader'
  'wayland'
  'xcb-util-wm'
)
makedepends=(
  'autoconf-archive'
  'cargo'
  'cbindgen'
  'clang'
  'cmake'
  'curl'
  'git'
  'glslang'
  'lld'
  'nasm'
  'ninja'
  'pkgconf'
  'python'
  'qt6-positioning'
  'qt6-shadertools'
  'qt6-tools'
  'tar'
  'tomlplusplus'
  'unzip'
  'vulkan-headers'
  'wayland-protocols'
  'zip'
)
optdepends=(
  '1password-cli: 1Password password autofill'
  'libsecret: Secret Service password autofill'
  'pass: pass password autofill'
  'mpv: "Play in mpv" page action'
)
# '!strip': Release binaries already omit debug info, and GNU strip corrupts vcpkg's data-only
# libicudata.so.78 ELF headers (causing ld.so SIGSEGV during relocation).
options=('!lto' '!debug' '!strip')
source=(
  "ravel::git+${_ravel_git}#commit=${_ravel_rev}"
  "ladybird::git+https://github.com/LadybirdBrowser/ladybird.git#commit=${_ladybird_rev}"
  "easylist-${_easylist_rev}.tar.gz::https://github.com/easylist/easylist/archive/${_easylist_rev}.tar.gz"
)
sha256sums=('SKIP' 'SKIP' '4856b8f5537f57a8fff1d6c335fd3e673f51bf1feb2510d8d7e487b68a4b6d2d')

prepare() {
  cd "$srcdir/ravel"
  local pinned pinned_lists
  pinned="$(python -c 'import json; print(json.load(open("pins/ladybird.json"))["rev"])')"
  if [ "$pinned" != "$_ladybird_rev" ]; then
    echo "error: _ladybird_rev ($_ladybird_rev) != pins/ladybird.json rev ($pinned)" >&2
    return 1
  fi
  pinned_lists="$(python -c 'import json; print(json.load(open("pins/content-blocker-lists.json"))["rev"])')"
  if [ "$pinned_lists" != "$_easylist_rev" ]; then
    echo "error: _easylist_rev ($_easylist_rev) != pins/content-blocker-lists.json rev ($pinned_lists)" >&2
    return 1
  fi

  # Apply Ravel's temporary Ladybird patch queue in name order (same as flake.nix).
  local patch_file
  shopt -s nullglob
  for patch_file in "$srcdir/ravel/pins/ladybird-patches"/[0-9][0-9][0-9][0-9]-*.patch; do
    if git -C "$srcdir/ladybird" apply --reverse --check "$patch_file" >/dev/null 2>&1; then
      continue
    fi
    git -C "$srcdir/ladybird" apply --check "$patch_file"
    git -C "$srcdir/ladybird" apply "$patch_file"
  done
  shopt -u nullglob

  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  # 1. Pinned upstream Ladybird engine (upstream's Linux build flow + Ravel patch queue).
  rm -rf "$srcdir/engine-stage"
  if [ -n "${RAVEL_PREBUILT_ENGINE_STAGE:-}" ] && [ -d "${RAVEL_PREBUILT_ENGINE_STAGE}${_engine_prefix}" ]; then
    mkdir -p "$srcdir/engine-stage$(dirname "$_engine_prefix")"
    cp -a "${RAVEL_PREBUILT_ENGINE_STAGE}${_engine_prefix}" "$srcdir/engine-stage$_engine_prefix"
  else
    cd "$srcdir/ladybird"
    # Arch's default makepkg.conf GCC flags (e.g. -fstack-clash-protection, -Wp,-D_GLIBCXX_ASSERTIONS)
    # can break third-party vcpkg C/C++ ports built with Clang; let Ladybird's preset control flags.
    env -u CFLAGS -u CXXFLAGS -u LDFLAGS python Meta/ladybird.py deps --preset Release
    # Free vcpkg scratch buildtrees/downloads immediately before compiling Ladybird.
    rm -rf Build/vcpkg-release/buildtrees Build/vcpkg-release/downloads Build/vcpkg-release/packages
    local triplet
    triplet="$(python -c "import sys; sys.path.insert(0, 'Meta'); from Utils.host_platform import Platform; from Utils.vcpkg_deps import determine_triplet; print(determine_triplet(Platform(), 'Release'))")"
    export LADYBIRD_SOURCE_DIR="$PWD"
    export VCPKG_ROOT="$PWD/Build/vcpkg-release"
    export PATH="$PATH:$VCPKG_ROOT"
    env -u CFLAGS -u CXXFLAGS -u LDFLAGS cmake --preset Release -S . -B Build/release \
      -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_INSTALL_PREFIX="$_engine_prefix" \
      -DCMAKE_C_COMPILER=clang \
      -DCMAKE_CXX_COMPILER=clang++ \
      -DLADYBIRD_BASELINE_CPU_TARGET=ON \
      -DLADYBIRD_ENABLE_LTO=OFF \
      -DENABLE_INSTALL_HEADERS=ON \
      -DBUILD_TESTING=OFF \
      -DVCPKG_MANIFEST_INSTALL=OFF \
      -DVCPKG_TARGET_TRIPLET="$triplet" \
      -DVCPKG_HOST_TRIPLET="$triplet"
    if ! grep -q '^USE_VULKAN_DMABUF_IMAGES:BOOL=ON$' Build/release/CMakeCache.txt; then
      echo "error: Ladybird configured without USE_VULKAN_DMABUF_IMAGES=ON (check glslang/vulkan-headers/libdrm)" >&2
      return 1
    fi
    # Since Dec 25 2026 Ladybird keeps its Rust commands in scripts of their own, outside the ninja files.
    if {
      grep -rlE --include='*.ninja' -- '-march=native|target-cpu=native' Build/release
      grep -rlsE -- '-march=native|target-cpu=native' Build/release/cargo/replay/commands
    } | grep -q .; then
      echo "error: Ladybird build still uses -march=native / target-cpu=native" >&2
      return 1
    fi
    env -u CFLAGS -u CXXFLAGS -u LDFLAGS cmake --build Build/release
    DESTDIR="$srcdir/engine-stage" cmake --install Build/release
  fi

  # 2. Build-time SDK overlay (same steps as the ladybirdSdk derivation in flake.nix).
  rm -rf "$srcdir/ladybird-sdk"
  bash "$srcdir/ravel/packaging/scripts/make-ladybird-sdk.sh" \
    "$srcdir/engine-stage$_engine_prefix" "$srcdir/ladybird" "$srcdir/ladybird-sdk"

  # 3. Offline content-blocking filter lists (RAV-71).
  rm -rf "$srcdir/content-blocking"
  python "$srcdir/ravel/scripts/build-block-lists.py" \
    --src "$srcdir/easylist-${_easylist_rev}" \
    --pin "$srcdir/ravel/pins/content-blocker-lists.json" \
    --licenses "$srcdir/ravel/packaging/content-blocking" \
    --out "$srcdir/content-blocking"

  # 4. Qt Quick shell, linked against the staged engine but pointing at its final path. Built outside
  # the checkout: a build folder inside it makes git report changes, and every version label then says
  # +dev (RAV-198).
  cd "$srcdir/ravel"
  export CXXFLAGS="${CXXFLAGS:-} -ffile-prefix-map=$srcdir=. -fmacro-prefix-map=$srcdir=."
  local cmake_extra=()
  if [ -n "${RAVEL_BUILD_VERSION:-}" ]; then
    cmake_extra+=(-DRAVEL_BUILD_VERSION="$RAVEL_BUILD_VERSION")
  fi
  if [ -n "${RAVEL_BUILD_REV:-}" ]; then
    cmake_extra+=(-DRAVEL_BUILD_REV="$RAVEL_BUILD_REV")
  fi
  if [ -n "${RAVEL_BUILD_TIMESTAMP:-}" ]; then
    cmake_extra+=(-DRAVEL_BUILD_TIMESTAMP="$RAVEL_BUILD_TIMESTAMP")
  fi
  cmake -S shell -B "$srcdir/build-shell" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_C_COMPILER=clang \
    -DCMAKE_CXX_COMPILER=clang++ \
    -DCMAKE_EXE_LINKER_FLAGS="${LDFLAGS:-} -fuse-ld=lld -Wl,--enable-new-dtags -Wl,-z,relro,-z,now" \
    -DRAVEL_LADYBIRD_SDK_DIR="$srcdir/ladybird-sdk" \
    -DRAVEL_LADYBIRD_RUNTIME_PREFIX="$_engine_prefix" \
    -DRAVEL_CHANNEL="${RAVEL_CHANNEL:-Nightly}" \
    -DRAVEL_BUILT_WITH="${RAVEL_BUILT_WITH:-AUR}" \
    -DRAVEL_BUILD_TESTS=OFF \
    -DRAVEL_EMBED_DEV_QT_PATHS=OFF \
    "${cmake_extra[@]}"
  cmake --build "$srcdir/build-shell"

  # 5. Rust CLI and opt-in automation daemon.
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=. -C link-arg=-Wl,-z,relro,-z,now"
  cargo build --release --locked --offline -p raveld -p ravel-cli
}

check() {
  cd "$srcdir/ravel"
  cargo test --release --locked --offline --workspace
  local sandbox
  sandbox="$(mktemp -d)"
  mkdir -p "$sandbox/config" "$sandbox/data" "$sandbox/state" "$sandbox/cache" "$sandbox/run"
  chmod 700 "$sandbox/run"
  local rc=0
  env -u DISPLAY -u WAYLAND_DISPLAY \
    HOME="$sandbox" \
    XDG_CONFIG_HOME="$sandbox/config" \
    XDG_DATA_HOME="$sandbox/data" \
    XDG_STATE_HOME="$sandbox/state" \
    XDG_CACHE_HOME="$sandbox/cache" \
    XDG_RUNTIME_DIR="$sandbox/run" \
    QT_QPA_PLATFORM=offscreen \
    RAVEL_NO_SESSION=1 \
    LADYBIRD_PREFIX="$srcdir/engine-stage$_engine_prefix" \
    LADYBIRD_LIBEXEC_DIR="$srcdir/engine-stage$_engine_prefix/libexec" \
    LD_LIBRARY_PATH="$srcdir/engine-stage$_engine_prefix/lib" \
    RAVEL_CONTENT_BLOCKER_LISTS_DIR="$srcdir/content-blocking" \
    "$srcdir/build-shell/ravel-shell" --smoke-test || rc=$?
  rm -rf "$sandbox"
  return "$rc"
}

package() {
  cd "$srcdir/ravel"
  DESTDIR="$pkgdir" cmake --install "$srcdir/build-shell"
  install -Dm755 target/release/raveld "$pkgdir/usr/bin/raveld"
  install -Dm755 target/release/ravel "$pkgdir/usr/bin/ravel"

  # Private engine runtime: libraries, helper processes and resources only.
  install -dm755 "$pkgdir/usr/lib/ravel"
  cp -a "$srcdir/engine-stage$_engine_prefix" "$pkgdir/usr/lib/ravel/"
  rm -rf "${pkgdir:?}${_engine_prefix:?}/bin" \
    "$pkgdir$_engine_prefix/include" \
    "$pkgdir$_engine_prefix/lib/cmake" \
    "$pkgdir$_engine_prefix/lib/pkgconfig" \
    "$pkgdir$_engine_prefix/share/applications" \
    "$pkgdir$_engine_prefix/share/icons" \
    "$pkgdir$_engine_prefix/share/metainfo"

  install -Dm644 packaging/com.ravelbrowser.ravel.desktop \
    "$pkgdir/usr/share/applications/com.ravelbrowser.ravel.desktop"
  install -Dm644 packaging/flatpak/com.ravelbrowser.ravel.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.ravelbrowser.ravel.metainfo.xml"
  install -Dm644 packaging/ravel.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/ravel.svg"
  local size variant
  for size in 64 128 256 512; do
    install -Dm644 "packaging/icons/hicolor/${size}x${size}/apps/ravel.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/ravel.png"
  done
  for variant in carbon vapor slate indigo; do
    install -Dm644 "packaging/icons/variants/ravel-${variant}.png" \
      "$pkgdir/usr/share/ravel/icons/ravel-${variant}.png"
  done
  # RAV-60: launcher recipes (plain text, about 30 KB), to read or copy by hand.
  install -dm755 "$pkgdir/usr/share/ravel"
  cp -r integrations/launchers "$pkgdir/usr/share/ravel/launchers"
  # RAV-71: offline content-blocking filter lists and their licenses.
  cp -r "$srcdir/content-blocking" "$pkgdir/usr/share/ravel/content-blocking"
  install -Dm644 shell/qml/licenses/lucide.txt "$pkgdir/usr/share/licenses/$pkgname/lucide.txt"
  # This recipe also builds tagged releases predating the shared notice script.
  python - > "$pkgdir/usr/share/licenses/$pkgname/Rust-crates.txt" <<'PYNOTICE'
import tomllib
from pathlib import Path
print("Third-party Rust packages in Ravel's lockfile")
for crate in tomllib.loads(Path("Cargo.lock").read_text())["package"]:
    if "source" in crate:
        name, version = crate["name"], crate["version"]
        print(f"{name} {version}  https://crates.io/crates/{name}/{version}")
PYNOTICE
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/ladybird/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ladybird"
  # RAV-195: Inter, the interface font inside ravel-shell.
  install -Dm644 shell/fonts/Inter-LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.inter"
  install -Dm644 packaging/content-blocking/NOTICE.txt \
    "$pkgdir/usr/share/licenses/$pkgname/content-blocking-NOTICE.txt"
  install -Dm644 packaging/content-blocking/LICENSE-GPL-3.0.txt \
    "$pkgdir/usr/share/licenses/$pkgname/content-blocking-LICENSE-GPL-3.0.txt"
  install -Dm644 packaging/content-blocking/LICENSE-CC-BY-SA-3.0.txt \
    "$pkgdir/usr/share/licenses/$pkgname/content-blocking-LICENSE-CC-BY-SA-3.0.txt"
}
