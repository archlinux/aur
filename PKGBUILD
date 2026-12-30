# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=geocheck-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Check where the internet thinks you are and how directly you reach it"
arch=('x86_64' 'aarch64')
url="https://github.com/remnawave/geocheck"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/geocheck_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/geocheck_linux_arm64.tar.gz")
sha256sums_x86_64=('61404d5e1073c09a2f367996f33b8c955d099ec3dd44e7c34bc493e180f087f3')
sha256sums_aarch64=('90574c020712885c7e5e94a30ee6362a7def99220a18195a9e9ff90259225bc4')

package() {
  install -Dm755 "geocheck" "${pkgdir}/usr/bin/geocheck"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
