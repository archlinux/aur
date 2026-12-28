# Maintainer: agony <27015 at riseup dot net>

pkgname=sara
pkgver=0.12.9
pkgrel=1
pkgdesc='Architecture documents and requirements as an interconnected knowledge graph'
arch=('x86_64' 'aarch64')
url='https://github.com/cledouarec/sara'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/sara-cli-v${pkgver}.tar.gz")
sha256sums=('9535847b37b725ca8c2cac36b8b96bed28902ac69e72139815259a6d7efb7da1')

prepare() {
  cd "${pkgname}-sara-cli-v${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgname}-sara-cli-v${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${pkgname}-sara-cli-v${pkgver}"
  [[ "$(target/release/sara --version)" == "sara ${pkgver}" ]]
  [[ "$(target/release/sara --no-color --no-emoji -r examples/smart-home check | tail -n 1)" == '[OK] Check passed' ]]
}

package() {
  cd "${pkgname}-sara-cli-v${pkgver}"
  install -Dm755 target/release/sara -t "${pkgdir}/usr/bin"
}
