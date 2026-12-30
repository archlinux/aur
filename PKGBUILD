# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clausura-bin
pkgver=2.2.0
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
sha256sums_x86_64=('14343c16ed3debeadde3811b166b0cc9bc494d3328421e976ed5678864a3f63a')
sha256sums_aarch64=('5e6eb4db194ae2e790f60ac61607afdaa07162b50de07ed57e1598b217a3332e')

package() {
  install -Dm755 "clausura" "${pkgdir}/usr/bin/clausura"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
