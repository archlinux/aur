# Maintainer: Nauris Steins <me@naurissteins.com>
pkgname=sweets-git
pkgver=r1430.g7a5bdbd3
pkgrel=1
pkgdesc='Dynamic Wayland compositor with Lua configuration (development branch)'
arch=('x86_64' 'aarch64')
url='https://github.com/sweetwm/Sweets'
license=('GPL-3.0-or-later')
depends=('cairo' 'glib2' 'glibc' 'libgcc' 'libglvnd' 'libinput>=1.23'
         'libxkbcommon' 'mesa' 'pango' 'seatd' 'systemd-libs' 'wayland')
makedepends=('git' 'libdrm' 'rust')
optdepends=('foot: default terminal shortcut'
            'xorg-xwayland: run X11 applications'
            'xdg-desktop-portal-gtk: file chooser and other desktop portals'
            'xdg-desktop-portal-wlr: screenshot and screen sharing portals')
provides=('sweets')
conflicts=('sweets' 'sweets-bin')
# Keep Sweets' own release LTO and the symbols used in session backtraces.
options=('!strip' '!debug' '!lto')
source=("sweets::git+$url.git#branch=unstable")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/sweets" || return
  local revision commit
  revision=$(git rev-list --count HEAD) || return
  commit=$(git rev-parse --short=8 HEAD) || return
  printf 'r%s.g%s\n' "$revision" "$commit"
}

prepare() {
  cd "$srcdir/sweets" || return
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$srcdir/sweets" || return

  # Keep generated Smithay source paths independent of the build directory.
  local rustflags=${CARGO_ENCODED_RUSTFLAGS-}
  if [[ ! -v CARGO_ENCODED_RUSTFLAGS && -n ${RUSTFLAGS:-} ]]; then
    local -a flags
    read -r -a flags <<< "${RUSTFLAGS//$'\n'/ }"
    printf -v rustflags '%s\x1f' "${flags[@]}"
    rustflags=${rustflags%$'\x1f'}
  fi
  CARGO_ENCODED_RUSTFLAGS="${rustflags:+$rustflags$'\x1f'}--remap-path-prefix=$srcdir=/usr/src/debug/$pkgname" \
    CARGO_TARGET_DIR=target cargo build --frozen --release --workspace
}

package() {
  cd "$srcdir/sweets" || return
  bash packaging/install-tree "$pkgdir"
}
