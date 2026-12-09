# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=log4j-sniffer-bin
pkgver=1.22.0
pkgrel=1
pkgdesc="Scan archives for vulnerable log4j versions"
arch=('x86_64' 'aarch64')
url="https://github.com/palantir/log4j-sniffer"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/palantir/log4j-sniffer/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/log4j-sniffer-${pkgver}-linux-amd64.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/log4j-sniffer-${pkgver}-linux-arm64.tgz")
sha256sums=('8e6a8acf6633d0d7b746d458b5fa94df14c71906abfdfd9485c606483946a636')
sha256sums_x86_64=('c7443756d9e1b3990cb54c74b3d15e52834fb5df83089b8223be45468aba49b8')
sha256sums_aarch64=('4b3bee63fab327efb08175f1ba4ab01be46c1362b3603eb76d56c37a54914191')

package() {
  install -Dm755 "log4j-sniffer" "${pkgdir}/usr/bin/log4j-sniffer"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
