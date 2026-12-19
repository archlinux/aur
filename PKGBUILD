# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=vaultbook-lite
pkgver=0.1.0
pkgrel=1
pkgdesc="Read-only Polymarket order book viewer, latency monitor and trade simulator"
arch=('x86_64' 'aarch64')
url="https://github.com/franvault/vaultbook-lite"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0d0568510d0fddc420d0a2a8a491a1efaf690bdf63984aeaa89ae8eacf50695f')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "target/release/vaultbook" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE-APACHE" "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" "vaultbook.example.toml" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
