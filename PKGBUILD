# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=madmail-bin
pkgver=2.49.2
pkgrel=1
pkgdesc="Lightweight PGP-only mail server for Delta Chat"
arch=('x86_64' 'aarch64')
url="https://github.com/themadorg/madmail"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/themadorg/madmail/v${pkgver}/LICENCE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/madmail-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/madmail-linux-arm64.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('9eee007764b135fd5fed00465826fa2df6e0ee140a34921e164eacbefbb65ee0')
sha256sums_aarch64=('1865d1bb12d4b62b64017dadb6981004c8a9d612b74c2adc9d57f3926b972164')

package() {
  install -Dm755 "madmail" "${pkgdir}/usr/bin/madmail"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
