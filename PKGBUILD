# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nonograph-bin
pkgver=0.5.11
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
sha256sums_x86_64=('36c8d4906a50a4895dba25963d9b1835b9f392d6440b2318dcda015bb9cbaa68')
sha256sums_aarch64=('11699bd2296030ff5de8b20e97428591cbcc8c7583f7b0e7e6b84df852941eb0')

package() {
  install -Dm755 "./nonograph" "${pkgdir}/usr/bin/nonograph"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
