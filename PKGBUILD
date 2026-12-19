# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=komari-bin
pkgver=1.7.0
pkgrel=1
pkgdesc="A simple server monitor tool"
arch=('x86_64' 'aarch64')
url="https://github.com/komari-monitor/komari"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/komari-monitor/komari/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/komari-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/komari-linux-arm64")
sha256sums=('3f14ba28b2e275d15a274fb7c936e4fa9f6fe851d1ea96e7f7b9cd9badc4b016')
sha256sums_x86_64=('86d29588d92c0346caf2cdc90c325f4912d18d6813a5a39109769b3850bf1a4d')
sha256sums_aarch64=('adf7f25aa5c4a0d5cc35902ecfdf56bcfc472e741672942a2ed5da0241899ee8')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/komari"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
