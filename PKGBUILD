# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=docker-dash-bin
pkgver=0.1.6
pkgrel=1
pkgdesc="TUI management tool for containers"
arch=('x86_64' 'aarch64')
url="https://github.com/gustavocaso/docker-dash"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/gustavocaso/docker-dash/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/docker-dash_v${pkgver}_linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/docker-dash_v${pkgver}_linux-arm64")
sha256sums=('70fc0618959704955d05c496a4472f9f7570bdc8ec60a29f5df01aa526dc7ecf')
sha256sums_x86_64=('77c49712ca942824adce3cc00d3195a07f0975ef5c4a444183c89e12d9183bf9')
sha256sums_aarch64=('5389e17d840389373c564386adc1fc03d3a27f74f1a97da2ceebd2f77c7a5ecc')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/docker-dash"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
