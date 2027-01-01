# Maintainer: Olaf Wriggers <olaf@olwig.xyz>

pkgname=cosmic-ext-applet-drives
pkgver=0.2.2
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
b2sums=('37b760f571ec1ffd44308bb76c525cd556603516831b12f54a4f08eeb9c1d9df25a02707b0a39c96149f1267120c75a2d80b5b17ba137e3606df7164846a7fb0')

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
