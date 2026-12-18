# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sslip.io-bin
pkgver=6.2.1
pkgrel=1
pkgdesc="DNS server that resolves hostnames with embedded IP addresses to those addresses"
arch=('x86_64' 'aarch64')
url="https://github.com/cunnie/sslip.io"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/cunnie/sslip.io/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/sslip.io-dns-server-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/sslip.io-dns-server-linux-arm64")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('04fb3fb42d7ef6bdf2c541beff45ad6854e147e62045e7395168c7e7049c1830')
sha256sums_aarch64=('33a96410393c97e37b184e8c3e86e3691b7a491335e5ebbc7b75c718f57c778a')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/sslip.io-dns-server"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
