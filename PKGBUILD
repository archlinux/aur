# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nonograph-bin
pkgver=0.5.8
pkgrel=1
pkgdesc="Minimalist anonymous publishing tool"
arch=('x86_64' 'aarch64')
url="https://github.com/du82/nonograph"
license=('Unlicense')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nonograph-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nonograph-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d700567aa03743f21b8ecb5c8ed6dd7c58404c603e34247f2d67a418d944f491')
sha256sums_aarch64=('ea763efef53577a9e71dfa1797bd9db5932f9f4c2ed2fa357fa0049dc7c22b3d')

package() {
  install -Dm755 "./nonograph" "${pkgdir}/usr/bin/nonograph"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
