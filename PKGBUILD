# Maintainer: Antonio Tauro <eye at eyenx.ch>
pkgname=helm-docs
pkgver=1.15.1
pkgrel=1
pkgdesc="A tool for automatically generating markdown documentation for helm charts"
arch=('x86_64')
url="https://github.com/norwoodj/helm-docs"
license=('GPL-3.0-or-later')
depends=('helm')
source=("https://github.com/norwoodj/helm-docs/releases/download/v${pkgver}/helm-docs_${pkgver}_Linux_x86_64.tar.gz")
sha256sums=('cf91a800baa3da3443ffb0842317b0f9d2ecffb2deb598ddefd2bc53cd634b88')

package() {
	install -D -m755 "$srcdir"/helm-docs "$pkgdir/usr/bin/helm-docs"
}
