# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=pun
pkgver=0.4.3
pkgrel=1
pkgdesc="The ultrafast unified PHP toolchain. Format, lint, analyse and install your packages."
url="https://punphp.com/"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=()
makedepends=('cargo' 'git' 'openssl')
source=("git+https://github.com/shipfastlabs/pun.git#tag=v${pkgver}")
b2sums=('b9e037d344c1301bade41e0a35362799b04485b8cbf7fdb1d58d2a716072869f3b193e682531ad9f923c04c9c2441691604c9026b158c01a0a725b8fcb0c15b3')

prepare() {
  cd "${srcdir}/${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${srcdir}/${pkgname}"
  export CFLAGS="$CFLAGS -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${srcdir}/${pkgname}"
  export CFLAGS="$CFLAGS -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --all-features
}

package() {
  cd "${srcdir}/${pkgname}"
  install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" LICENSE
}
