# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=pi-env
pkgver=1.12.0
pkgrel=2
pkgdesc="Remote execution environment daemon for Pi"
arch=('x86_64' 'aarch64')
url="https://github.com/earendil-works/pi"
license=('MIT')
depends=('libgcc' 'glibc')
makedepends=('cargo')
# AWS-LC's C and assembly objects are linked by Rust, not GCC's LTO linker.
options=('!lto')

source=("${url}/releases/download/v${pkgver}/pi-${pkgver}-source.tar.gz")
sha256sums=('fd11c78280adc9c2c06e4c013e7639c598d4cc8e9a260c25160c294e7b64689d')

prepare() {
  cd "pi-${pkgver}/packages/env/daemon"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "pi-${pkgver}/packages/env/daemon"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_PROFILE_RELEASE_STRIP=false
  cargo build --frozen --release --all-features
}

check() {
  cd "pi-${pkgver}/packages/env/daemon"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features
}

package() {
  cd "pi-${pkgver}"

  install -Dm755 packages/env/daemon/target/release/pi-env "$pkgdir/usr/bin/pi-env"
  install -Dm644 packages/env/{README,CHANGELOG}.md -t "$pkgdir/usr/share/doc/$pkgname/"
  cp -r packages/env/docs "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
