# Maintainer: Olaf Wriggers <olaf@olwig.xyz>

pkgname=cosmic-ext-applet-drives
pkgver=0.2.3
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
b2sums=('97b61a388c060de5173c9bcfa34ceed702a1950ca0146b876a5ce204ef601bc0e671e8d49a32da4cdcaa4c37387f813e696ef7c26a02abc52b708dc293508207')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable

  # TODO: add --locked if upstream updated Cargo.lock
  cargo fetch --target host-tuple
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
