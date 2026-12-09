# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zentinel-bin
pkgver=26.12_12
pkgrel=1
pkgdesc="Security-first reverse proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/zentinelproxy/zentinel"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zentinelproxy/zentinel/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zentinel-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zentinel-${pkgver}-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('8df1f43a856b02fcaf44d71fc22055c25b5316376324e8a003a4ec86f0f7852e')
sha256sums_aarch64=('e7b9ca634db203f1b8edc129232c481254d15124b767bc8c99897170d616962c')

package() {
  install -Dm755 "./zentinel" "${pkgdir}/usr/bin/zentinel"
  install -Dm755 "./zentinel-echo-agent" "${pkgdir}/usr/bin/zentinel-echo-agent"
  install -Dm755 "./zentinel-gateway" "${pkgdir}/usr/bin/zentinel-gateway"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
