# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sslx-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Inspect, grade and manage TLS certificates from the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/glincker/sslx"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/glincker/sslx/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/sslx-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/sslx-linux-aarch64")
sha256sums=('8cd2efd2d2a32bf562c0172171bdf49afe5031d33d2cc3d0672363798f9fa52a')
sha256sums_x86_64=('d055dda6447afbfbc86bf0cf722cc6b48f7354895e31f16c06f12bd773c11360')
sha256sums_aarch64=('8a8d763be83cb75a3ba8c33c49a3a0ba6d987d1ba31e44f123e23d9911ac29bf')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/sslx"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
