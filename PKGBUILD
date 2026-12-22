# Maintainer: Thien An Dang Thanh <thienandangthanh@gmail.com>
# Contributor: GT610 <myddz1005@163.com>
# Contributor: gabriel <gabriwinter@gmail.com>

pkgname=gnome-shell-extension-zorin-taskbar
_name=zorin-taskbar
pkgver=74.2.1
pkgrel=1
pkgdesc="Various settings and changes for the panel in Zorin Desktop."
arch=('any')
url="https://github.com/ZorinOS/zorin-taskbar"
license=('GPL-2.0')
depends=('gnome-shell')
options=('!emptydirs' '!strip')
install=${pkgname}.install
source=(${_name}-${pkgver}.tar.gz::https://github.com/ZorinOS/${_name}/archive/refs/tags/${pkgver}.tar.gz)
md5sums=('1e36d3a131e943c950848654b215d312')
sha256sums=('1bce0bc978f815395079b000634df8095af8b53989129d92ed8531d7a5adfe17')

build() {
  cd "${srcdir}"/${_name}-${pkgver}
  make
}

package() {
  cd "${srcdir}"/${_name}-${pkgver}
  make DESTDIR="${pkgdir}" VERSION="${pkgver}" install
}
