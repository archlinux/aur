# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=laravel
pkgver=0.2.7
pkgrel=1
pkgdesc="The Laravel application installer. Allows you to run laravel new."
arch=('x86_64' 'armv6h' 'armv7h' 'aarch64')
url="https://github.com/laravel/cli"
license=('MIT')
makedepends=('cargo')
checkdepends=('git' 'go' 'php')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/laravel/cli/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('9c6c4cb0e13c6cfb8c5d65552c503075f5048a1e8bb551768f5d55482366a13909a0241271de08ca4528df3f9c6adfbee14f9ac1b62e41a2d61da46a6da72f69')

prepare() {
  cd "${srcdir}/cli-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${srcdir}/cli-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "${srcdir}/cli-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features
}

package() {
  cd "${srcdir}/cli-${pkgver}"

  install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
  install -D -m644 "LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
