# Maintainer:
# Contributor: Andrea Feletto <andrea@andreafeletto.com>
# Contributor: Daurnimator <daurnimator@archlinux.org>

: ${_branch:=main}
: ${_ver_wlr:=0.20}

: ${ZVM_PATH:=$SRCDEST/zvm-data}
export ZVM_PATH

_pkgname="river"
pkgname="$_pkgname-git"
pkgver=0.5.r31.g27a353d
pkgrel=1
pkgdesc="A dynamic tiling wayland compositor"
url='https://codeberg.org/river/river'
license=('GPL-3.0-only')
arch=('x86_64')

depends=(
  'libevdev'
  'libinput'
  'libxkbcommon'
  'pixman'
  'wayland'
  "wlroots${_ver_wlr}"
  'xorg-xwayland'
)
makedepends=(
  'git'
  'scdoc'
  'wayland-protocols'
  'zvm' # AUR
)

provides=(
  "$_pkgname"
  'wayland-compositor'
)
conflicts=(
  "$_pkgname"
  'river-classic'
)

_pkgsrc="codeberg.$_pkgname"
source=("$_pkgsrc"::"git+$url.git#branch=$_branch")
sha256sums=('SKIP')

_zig_setup() {
  export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"

  local _zigver _zigpath _target
  _zigver="$(grep -Pom1 '(?<=-)[0-9.]+(?=\.tar\.xz)' "$_pkgsrc/.builds/archlinux.yml")"
  _zigpath="$ZVM_PATH/${_zigver:?zig version not found}"

  [ ! -e "$_zigpath" ] && zvm install "$_zigver"
  export PATH="$_zigpath:$PATH"

  _zig_options=(
    --summary all
    --prefix /usr
    --search-prefix /usr
    -Dtarget="$CARCH-linux.6.12-gnu.2.42"
    -Dcpu=baseline
    -Dpie
    -Doptimize=ReleaseSafe
    -Dxwayland
  )
}

prepare() {
  _zig_setup

  cd "$_pkgsrc"

  # fix error: unable to find dynamic system library
  sed -i '/translate_c\.linkSystemLibrary("libinput/a translate_c.addCFlags(\&[_][]const u8{"-L", "/usr/lib"});' build.zig

  zig build --fetch=all
}

pkgver() {
  cd "$_pkgsrc"
  git describe --long --tags --abbrev=7 --exclude='*[a-zA-Z][a-zA-Z]*' \
    | sed -E 's/^[^0-9]*//;s/\.[0-9]+-([^-]*-g)/-r\1/;s/-/./g'
}

build() {
  _zig_setup

  cd "$_pkgsrc"
  DESTDIR="out" zig build "${_zig_options[@]}"
}

check() {
  _zig_setup

  cd "$_pkgsrc"
  zig build test "${_zig_options[@]}"
}

package() {
  cd "$_pkgsrc"
  cp -a out/* "$pkgdir"
  install -Dm644 contrib/river.desktop -t "$pkgdir/usr/share/wayland-sessions/"
}
