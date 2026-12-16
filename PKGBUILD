pkgname=evbunpack-bin
pkgver=0.0.4
pkgrel=1
pkgdesc='Rust implementation of the Enigma Virtual Box unpacker (CLI, prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/vrdons/evbunpack-rs'
license=('Apache-2.0')
provides=('evbunpack')
conflicts=('evbunpack')
depends=('gcc-libs')
options=('!strip' '!debug')

source_x86_64=("evbunpack-x86_64-unknown-linux-gnu-${pkgver}.tar.gz::https://gitlab.com/api/v4/projects/vrdons%2Fevbunpack-rs/packages/generic/evbunpack/${pkgver}/evbunpack-x86_64-unknown-linux-gnu-${pkgver}.tar.gz")
source_aarch64=("evbunpack-aarch64-unknown-linux-gnu-${pkgver}.tar.gz::https://gitlab.com/api/v4/projects/vrdons%2Fevbunpack-rs/packages/generic/evbunpack/${pkgver}/evbunpack-aarch64-unknown-linux-gnu-${pkgver}.tar.gz")
sha256sums_x86_64=('7496296682cd508f9a274ea9876e6939aa6284f0b536a3bf5553501fc0f815e4')
sha256sums_aarch64=('a88133677a8caa1d3c95c4bdb8d31b8d82aeb7f8f07a5d6fa71634e46e809796')

package() {
  install -Dm755 evbunpack "${pkgdir}/usr/bin/evbunpack"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
