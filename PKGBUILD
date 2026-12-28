# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clausura-bin
pkgver=2.1.0
pkgrel=1
pkgdesc="CI-native agent CLI for deterministic pipeline gating"
arch=('x86_64' 'aarch64')
url="https://github.com/liuyanghejerry/Clausura"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/liuyanghejerry/Clausura/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/clausura-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/clausura-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('2e26b89e002af54f06397f66e2a4aa3baa72225fbc16e099a69a87439fd6b06e')
sha256sums_x86_64=('786728248de83949821b493ffca1ab7bd8805a8aa52cf3bd012dbd63d6f34815')
sha256sums_aarch64=('980d35b98727d1a11d2825e04dda79b0041de6e6190f472d53cbf753cf9e3f08')

package() {
  install -Dm755 "clausura" "${pkgdir}/usr/bin/clausura"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
