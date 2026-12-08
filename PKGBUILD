# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=defang-bin
pkgver=3.16.2
pkgrel=1
pkgdesc="Develop once, deploy anywhere with Defang"
arch=('x86_64' 'aarch64')
url="https://github.com/DefangLabs/defang"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/DefangLabs/defang/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/defang_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/defang_${pkgver}_linux_arm64.tar.gz")
sha256sums=('247ea7420e81bed3bc84fe0aa8888b25fe7f117bae779c83c3e7756f57fcd391')
sha256sums_x86_64=('e7a2fa677de139261a31e1f564ec2e7cedf000314d3d73db06d9c797e3fb755c')
sha256sums_aarch64=('3c89f29863d02d6dcdd7c22addd450fe9c91c07f713edfd0e0b3b4b81fef4160')

package() {
  install -Dm755 "defang" "${pkgdir}/usr/bin/defang"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
