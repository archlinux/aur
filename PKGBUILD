# Maintainer: Nico Jensch <root at dr460nf1r3 dot org>

pkgname=qhostty-git
pkgver=1.4.1.r18600.g585ee4c
pkgrel=1
pkgdesc='Native Qt 6 frontend for the Ghostty terminal core'
arch=(x86_64 aarch64)
url='https://github.com/dr460nf1r3/qhostty'
license=(MIT)
depends=(fontconfig
  freetype2
  glibc
  harfbuzz
  kcolorscheme
  kconfig
  kglobalaccel
  kio
  knotifications
  kparts
  kwindowsystem
  'layer-shell-qt>=6.6'
  libgcc
  libglvnd
  libpng
  libstdc++
  libxcb
  libxkbcommon
  libxkbcommon-x11
  opengl-driver
  plasma-activities
  purpose
  qt6-base
  qt6-multimedia
  wayland
  zlib)
makedepends=(cmake
  git
  ncurses
  ninja
  qt6-tools
  zvm)
optdepends=('kio-extras: previews of more file formats'
  'qt6-wayland: native Wayland platform plugin')
# Qhostty installs the Ghostty terminfo, shell integration, themes and
# syntax files itself, at the same paths as the Ghostty packages.
provides=(qhostty ghostty-terminfo ghostty-shell-integration)
conflicts=(qhostty ghostty ghostty-terminfo ghostty-shell-integration)
source=("qhostty::git+$url.git")
sha256sums=('SKIP')

_pkgsrc=qhostty

# The Ghostty version lives in build.zig.zon ("1.4.1-dev"), upstream tags
# releases as vX.Y.Z-qhostty. There is no stable tag to describe from,
# because the history is rebased on upstream every day.
_appver() {
  sed -n 's/^[[:space:]]*\.version = "\([0-9][0-9.]*\).*/\1/p' build.zig.zon | head -n1
}

pkgver() {
  cd "$_pkgsrc"
  printf '%s.r%s.g%s' "$(_appver)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

_zig_setup() {
  export ZVM_PATH="${ZVM_PATH:-$SRCDEST/zvm-data}"
  local _zigver _zigpath
  _zigver="$(grep -Po '\.minimum_zig_version = "\K[0-9.]+' "$srcdir/$_pkgsrc/build.zig.zon")"
  _zigpath="$ZVM_PATH/${_zigver:?zig version not found}"
  [ ! -e "$_zigpath" ] && zvm install "$_zigver"
  export PATH="$_zigpath:$PATH"
}

prepare() {
  cd "$_pkgsrc"
  _zig_setup
  export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
  ./nix/build-support/fetch-zig-cache.sh

  # zig 0.17: "zig fetch" also keeps the tarball in p/, and "zig build" unpacks
  # it with its top folder kept, which gives a different hash. Keep only the
  # unpacked dirs.
  find "$ZIG_GLOBAL_CACHE_DIR/p" -maxdepth 1 -type f -delete
}

build() {
  cd "$_pkgsrc"
  _zig_setup
  export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"

  # Qt private API breaks with each Arch Qt rebuild.
  cmake -S qt -B build -G Ninja \
    -DQHOSTTY_GENERIC_WAYLAND_BLUR=OFF \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DQHOSTTY_GHOSTTY_OPTIMIZE=ReleaseFast \
    -DQHOSTTY_GHOSTTY_CPU=baseline \
    -DQHOSTTY_GHOSTTY_VERSION="${pkgver%%.r*}-r${pkgver#*.r}"
  cmake --build build
}

check() {
  cd "$_pkgsrc"
  ctest --test-dir build --output-on-failure -E single_instance
}

package() {
  cd "$_pkgsrc"
  DESTDIR="$pkgdir" cmake --install build
  # ncurses has this entry. Only xterm-ghostty is missing there.
  rm -f "$pkgdir/usr/share/terminfo/g/ghostty"
  install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
