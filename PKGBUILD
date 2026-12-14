# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=olaf-bin
pkgver=4.0.0
pkgrel=1
pkgdesc="Lightweight, portable acoustic fingerprinting system"
arch=('x86_64' 'aarch64')
url="https://github.com/JorenSix/Olaf"
license=('AGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/JorenSix/Olaf/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/olaf_cli-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/olaf_cli-linux-aarch64.tar.gz")
sha256sums=('d11d906d7e29af95d28b051cd89a064bb25ae27a5c407c9994626c47e13bdc8f')
sha256sums_x86_64=('f67df0e03126e8ed9f0acff41ffa3c1b8d6eb19324500cc9c60752407f6b3fb2')
sha256sums_aarch64=('e490c93fd837380ac5dd96944373da8d68cf36fad276a9d38f02c5c3ce1119fe')

package() {
  install -Dm755 "olaf" "${pkgdir}/usr/bin/olaf"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
