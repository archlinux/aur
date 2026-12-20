pkgname=evbunpack-bin
pkgver=0.0.5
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
sha256sums_x86_64=('6efc0d053d786255eb991072f36606ffb210ffc80566871e059b24beacad8ac4')
sha256sums_aarch64=('b47fd640a0fe6754df95097c2c5b4cdb42b41250c0804342dade39fc831f5245')

package() {
  install -Dm755 evbunpack "${pkgdir}/usr/bin/evbunpack"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
