# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=(
  piko-git
  piko-gui-git
)
pkgbase=piko-git
pkgver=1.2.0.r1.g6510c0b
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
  'cargo'
  'git'
  'gtk4'
  'just'
  'libadwaita'
)
checkdepends=('desktop-file-utils')
source=('git+https://github.com/guinux/piko.git')
sha256sums=('SKIP')

pkgver() {
  cd "${pkgbase%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgbase%-git}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgbase%-git}"
  CFLAGS+=" -ffat-lto-objects"
  export ZSTD_SYS_USE_PKG_CONFIG=1
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  just build --frozen
}

check() {
  cd "${pkgbase%-git}"
  desktop-file-validate "crates/${pkgbase%-git}-gui/data/org.manjaro.Piko.desktop"
}

package_piko-git() {
  pkgdesc+=" (daemon and CLI)"
  provides=("${pkgname%-git}")
  conflicts=("${pkgname%-git}")

  cd "${pkgbase%-git}"
  just destdir="$pkgdir" _piko-copy

  install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_piko-gui-git() {
  pkgdesc+=" (desktop application)"
  depends=(
    'gtk4'
    'libadwaita'
    'piko-git'
    'polkit'
  )
  provides=("${pkgname%-git}")
  conflicts=("${pkgname%-git}")

  cd "${pkgbase%-git}"
   just destdir="$pkgdir" _gui-copy _daemon-copy _updates-copy

  install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname/"
}
