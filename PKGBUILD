# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=pun
pkgver=0.4.6
pkgrel=1
pkgdesc="The ultrafast unified PHP toolchain. Format, lint, analyse and install your packages."
url="https://punphp.com/"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc' 'libgcc' 'pcre2')
makedepends=('cargo' 'git' 'openssl')
source=("git+https://github.com/shipfastlabs/pun.git#tag=v${pkgver}")
b2sums=('073fb2c9cc626e4857ece76155607179502712f986812db1e53061ee609cb090f54a7cd25b3310b9461974c179718cd9a0003cfc103512f99aa7e9ce72ca9648')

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

# can't get check to work yet.
# check() {
#   cd "${srcdir}/${pkgname}"
#   export CFLAGS="$CFLAGS -ffat-lto-objects"
#   export RUSTUP_TOOLCHAIN=stable
#   export CARGO_TARGET_DIR=target
#   cargo test --frozen --all-features
# }

package() {
  cd "${srcdir}/${pkgname}"
  install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" LICENSE
}
