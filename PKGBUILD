# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=maple-bin
pkgver=3.4.11
pkgrel=1
pkgdesc="Local proxy for the Maple private AI chat service"
arch=('x86_64' 'aarch64')
url="https://github.com/MaplePrivacyLabs/Maple"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/MaplePrivacyLabs/Maple/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/maple-proxy-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/maple-proxy-linux-aarch64.tar.gz")
sha256sums=('076f3390f6342f51a64feadb9cd84d4ca41f56ebc6c2f9f1fe98fa255d853ad8')
sha256sums_x86_64=('0a6d3bd29858ac6e3e17774fef47ede4d7a94d77f5dc6bbc55181ab297bc9fd5')
sha256sums_aarch64=('78bc37595376f86fb325be70c0f90153e71a80762621452cb673e972e74448c5')

package() {
  install -Dm755 "maple-proxy" "${pkgdir}/usr/bin/maple-proxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
