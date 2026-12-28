# Maintainer: agony <27015 at riseup dot net>

pkgname=rscue
pkgver=0.18.0
pkgrel=1
pkgdesc='Fast Rust evaluator, validator and exporter for the CUE configuration language'
arch=('x86_64' 'aarch64')
url='https://github.com/cuenv/cuenv'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgname}/${pkgver}.tar.gz")
sha256sums=('f63d71693c1c204fe190e33ed69cad2e53df45d825230931620f0fb459e85ef8')

prepare() {
  cd "cuenv-${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "cuenv-${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p rscue-cli
}

check() {
  cd "cuenv-${pkgname}-${pkgver}"
  [[ "$(target/release/rscue version | head -n1)" == "rscue version ${pkgver}" ]]
  printf 'name: "demo"\n' > demo.cue
  [[ "$(target/release/rscue export --out yaml demo.cue)" == 'name: demo' ]]
}

package() {
  cd "cuenv-${pkgname}-${pkgver}"
  install -Dm755 target/release/rscue -t "${pkgdir}/usr/bin"
  install -Dm644 crates/rscue/LICENSE-MIT -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
