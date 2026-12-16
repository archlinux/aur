pkgname=evbunpack
pkgver=0.0.4
pkgrel=1
pkgdesc='Rust implementation of the Enigma Virtual Box unpacker (CLI)'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/vrdons/evbunpack-rs'
license=('Apache-2.0')
depends=('gcc-libs')
makedepends=('cargo')
source=("${pkgname}-rs-v${pkgver}.tar.gz::${url}/-/archive/v${pkgver}/${pkgname}-rs-v${pkgver}.tar.gz")
sha256sums=('e7bae0e0a1b0ae7c949cf329ef7d65e9991d1360f4b7ba5fb40366f79080cbe1')

prepare() {
  cd "${srcdir}/${pkgname}-rs-v${pkgver}"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-rs-v${pkgver}"
  cargo build --release --locked --offline --package evbunpack-cli
}

check() {
  cd "${srcdir}/${pkgname}-rs-v${pkgver}"
  cargo test --release --locked --offline --workspace
}

package() {
  cd "${srcdir}/${pkgname}-rs-v${pkgver}"

  install -Dm755 target/release/evbunpack \
    "${pkgdir}/usr/bin/evbunpack"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 cli/README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/cli/README.md"
}
