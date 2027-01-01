# Maintainer: Olaf Wriggers <olaf@olwig.xyz>

pkgname=cosmic-ext-applet-drives
pkgver=0.2.0
pkgrel=1
pkgdesc="A removable drives applet for the COSMIC™ desktop"
arch=('x86_64' 'aarch64')
url="https://github.com/cosmic-ext-orbit/cosmic-ext-applet-drives"
license=('GPL-3.0-only')
depends=(
  'cosmic-applets'
  'dbus'
  'glib2'
  'hicolor-icon-theme'
  'libgcc'
  'libxkbcommon'
  'udisks2'
  'wayland'
  'xdg-utils'
)
makedepends=(
  'cargo'
  'git'
  'just'
)
optdepends=(
  'gvfs: network shares'
)

conflicts=('cosmic-ext-applet-drives-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('233d52518f3b9f64ecb0d0b2eb8d0b593c1ee4b651e828c197cde347c40848249871f3f7885f27045ae17730cdb206029c8a3c763244e00b5abf4163cd5c40d2')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

package() {
  cd "$pkgname-$pkgver"
  just rootdir="$pkgdir" install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
