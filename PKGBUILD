# Maintainer: Nico Jensch <root at dr460nf1r3 dot org>

pkgname=qhostty
pkgver=1.4.0_qhostty10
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
provides=(ghostty-terminfo ghostty-shell-integration)
conflicts=(qhostty-git ghostty ghostty-terminfo ghostty-shell-integration)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/${pkgver/_/-}.tar.gz")
sha256sums=('530d86323d643c813d28da6d83f35304e8a7dad428c766f0007c2fa25cdb9870')

_pkgsrc="$pkgname-${pkgver/_/-}"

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
    -DQHOSTTY_VERSION="${pkgver/_/-}" \
    -DQHOSTTY_GHOSTTY_VERSION="${pkgver%%_*}"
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
