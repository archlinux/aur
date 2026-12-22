# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=(
  'piko'
  'piko-gui'
)
pkgbase=piko
pkgver=1.2.0
pkgrel=1
pkgdesc="A simple, secure ALPM package manager"
arch=('x86_64')
url="https://github.com/guinux/piko"
license=('Apache-2.0 OR MIT')
depends=(
  'glibc'
  'gpgme'
  'libgcc'
  'libgpg-error'
  'libseccomp'
  'zstd'
)
makedepends=(
  'git'
  'gtk4'
  'just'
  'libadwaita'
  'rust'
)
checkdepends=('desktop-file-utils')
source=("git+https://github.com/guinux/piko.git#tag=v$pkgver")
sha256sums=('c126caec490efab7ee08be18c2909d87d6440d54207096a696db9fdc000fe2b4')

prepare() {
  cd "$pkgbase"
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgbase"
  CFLAGS+=" -ffat-lto-objects"
  export ZSTD_SYS_USE_PKG_CONFIG=1
  export CARGO_TARGET_DIR=target
  just build --frozen
}

check() {
  cd "$pkgbase"
  desktop-file-validate "crates/$pkgbase-gui/data/org.manjaro.Piko.desktop"
}

package_piko() {
  pkgdesc+=" (CLI)"

  cd "$pkgbase"
  just destdir="$pkgdir" _piko-copy

  install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_piko-gui() {
  pkgdesc+=" (desktop application)"
  depends=(
    'gtk4'
    'libadwaita'
    'piko'
    'polkit'
  )

  cd "$pkgbase"
  just destdir="$pkgdir" _gui-copy _daemon-copy _updates-copy

  install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname/"
}
