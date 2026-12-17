# Maintainer: Denis A. Altoé Falqueto <denisfalqueto@gmail.com>
pkgname=odfedit
pkgver=2.22
pkgrel=1
pkgdesc="A tool for GrandOrgue ODF edition, and Hauptwerk to GrandOrgue ODF conversion"
arch=("x86_64")
url="https://github.com/GrandOrgue/OdfEdit"
license=('GPL-3.0-only')
depends=('glibc' 'zlib')
source=("https://github.com/GrandOrgue/OdfEdit/releases/download/v${pkgver}/OdfEdit-${pkgver}-linux.zip")
sha256sums=('9366f32ea6014ada56c95cde7e884d4e90284bd6e29d10c210124bda8f2d4468')

package() {
	cd "$srcdir"
	install -D -m 755 OdfEdit $pkgdir/usr/bin/OdfEdit
}
