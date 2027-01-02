# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tenderly-cli-bin
pkgver=1.8.0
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
sha256sums_x86_64=('a74b7db7660cf2249be635952d05ed4a6776211738b0a9c463240ee37ca6ba91')
sha256sums_aarch64=('b613b424922dcddef0c940fe72c9852daa57c593e043b40c7a53132ae2142a88')

package() {
  install -Dm755 "tenderly" "${pkgdir}/usr/bin/tenderly"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
