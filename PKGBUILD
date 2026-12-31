# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=(
  'piko'
  'piko-gui'
)
pkgbase=piko
pkgver=1.3.0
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
source=("git+https://github.com/guinux/piko.git#tag=v$pkgver")
sha256sums=('b7f16270999e0cd5827a0984d4f3346fb8764e5fe5ad4ac353f8b6d0a0ef0e84')

prepare() {
  cd "$pkgbase"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgbase"
  CFLAGS+=" -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export ZSTD_SYS_USE_PKG_CONFIG=1
  export CARGO_TARGET_DIR=target
  export CARGO_PROFILE_RELEASE_LTO=fat
  just build --frozen
}

check() {
  cd "$pkgbase"
  desktop-file-validate "crates/$pkgbase-gui/data/org.manjaro.Piko.desktop"
}

package_piko() {
  pkgdesc+=" (CLI)"

  cd "$pkgbase"
  just destdir="$pkgdir" piko-copy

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
  just destdir="$pkgdir" gui-copy daemon-copy updates-copy

  install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname/"
}
