# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=spive2d-bin
pkgver=0.1.66
pkgrel=1
pkgdesc="Simple Spine and Live2D viewer"
arch=('x86_64')
url="https://github.com/lmmtrr/spive2d"
license=('MIT')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lmmtrr/spive2d/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/spive2d_linux_x64")
sha256sums=('4754d4563318ebc537c98652331d7832b64cad539ed0be9e27154b1fb6ba5e0c')
sha256sums_x86_64=('98e53952b4d1509ff6e3890440ed6b93c57fbd1bdf57512527b3e153a71dab7e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/spive2d"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
