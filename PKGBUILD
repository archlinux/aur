# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tenderly-cli-bin
pkgver=1.7.4
pkgrel=1
pkgdesc="Smart contract error tracking, monitoring and alerting"
arch=('x86_64' 'aarch64')
url="https://github.com/Tenderly/tenderly-cli"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tenderly_${pkgver}_Linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tenderly_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('983e85ed9f809877ad7bf634873ab2a7d004badbc2a307968d0f7317d71c08e8')
sha256sums_aarch64=('b4fb8b5d93a0d9c2739d6508f6411090e8b30423c9a5e2d26128df2157c00d7e')

package() {
  install -Dm755 "tenderly" "${pkgdir}/usr/bin/tenderly"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
