# Maintainer: Alex Dewar <alex.dewar@gmx.co.uk>
pkgname=nodejs-markdown-table-formatter
_pkgname=${pkgname#nodejs-}
pkgver=2.1.0
pkgrel=1
pkgdesc="A tool for checking markdown table formatting and applying fixes"
arch=('any')
url="https://github.com/nvuillam/markdown-table-formatter"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("https://registry.npmjs.org/$_pkgname/-/$_pkgname-$pkgver.tgz")
noextract=("${_pkgname}-${pkgver}.tgz")

package() {
    npm install -g --prefix "${pkgdir}/usr" "${srcdir}/${_pkgname}-${pkgver}.tgz"

    # npm gives ownership of ALL FILES to build user
    # https://bugs.archlinux.org/task/63396
    chown -R root:root "${pkgdir}"
}
sha256sums=('84e0dbdce88ec5dc97ff7bfe05c1ca92914ece6c5644c08ea570de481729b049')
