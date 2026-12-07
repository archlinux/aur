# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reminal-bin
pkgver=3.22.43
pkgrel=1
pkgdesc="Access the windows, desktops and terminals of your machines from any browser"
arch=('x86_64' 'aarch64')
url="https://github.com/harshalgajjar/Reminal"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/harshalgajjar/Reminal/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/reminal_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/reminal_${pkgver}_linux_arm64.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('7905108d6042c230abdea5236f3e244398962ce9be3710aca233c37a68cf2591')
sha256sums_aarch64=('7d13c50ed26716d0c5aee2cc0e234095d48b38c42a07060be1a3f401c24fe031')

package() {
  install -Dm755 "reminal" "${pkgdir}/usr/bin/reminal"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
