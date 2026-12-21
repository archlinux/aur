# Maintainer: Antonio Tauro <eye at eyenx.ch>
# Co-Maintainer: Pascal Reeb <pascal@reeb.io>
pkgname=helm-docs
pkgver=1.16.1
pkgrel=1
pkgdesc="A tool for automatically generating markdown documentation for helm charts"
arch=('x86_64')
url="https://github.com/norwoodj/helm-docs"
license=('GPL-3.0-or-later')
depends=('helm')
source=("https://github.com/norwoodj/helm-docs/releases/download/v${pkgver}/helm-docs_${pkgver}_Linux_x86_64.tar.gz")
sha256sums=('cb5c16ef31b591c4cfe9c11ff164ec4df9edb9f62c479bfac32749a6af496f8a')

package() {
	install -D -m755 "$srcdir"/helm-docs "$pkgdir/usr/bin/helm-docs"
}
