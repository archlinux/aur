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
sha256sums_x86_64=('c5232c6d10627e321dd0e19c6d5527e1e955a10e58f6b4f6cd074aeb41329c17')
sha256sums_aarch64=('a884f31df6aacb23fd2efaae880106ee2e8aeb9d177534a1086e213e5b6a8511')

package() {
  install -Dm755 evbunpack "${pkgdir}/usr/bin/evbunpack"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
