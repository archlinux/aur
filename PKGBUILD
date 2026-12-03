# Maintainer: Thiago Lucio <thiago.dev.lucio@gmail.com>

pkgname=xdg-desktop-portal-jff-git
pkgbase=xdg-desktop-portal-jff
_pkgname=xdg-desktop-portal-jff
pkgver=0.0.1
pkgrel=1
pkgdesc='xdg-desktop-portal ScreenCast backend for the jff compositor (share a window or a monitor)'
arch=('x86_64' 'aarch64')
url='https://github.com/JFF-WM/xdg-desktop-portal-jff'
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'libpipewire'
  'pipewire'
  'xdg-desktop-portal'
)
makedepends=(
  'cargo'
  'clang'
  'git'
  'pkgconf'
)
optdepends=(
  'jff: the compositor this portal talks to'
  'fuzzel: default source picker (dmenu mode)'
  'wofi: alternative picker'
  'rofi: alternative picker'
  'xdg-desktop-portal-gtk: file chooser and the other portals'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!lto')
source=("$_pkgname::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf '0.0.1.r%s.g%s' \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$_pkgname"

  install -Dm755 target/release/jff-portal "$pkgdir/usr/bin/jff-portal"
  install -Dm644 data/jff.portal \
    "$pkgdir/usr/share/xdg-desktop-portal/portals/jff.portal"
  install -Dm644 data/org.freedesktop.impl.portal.desktop.jff.service \
    "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.jff.service"
  install -Dm644 data/xdg-desktop-portal-jff.service \
    "$pkgdir/usr/lib/systemd/user/xdg-desktop-portal-jff.service"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
