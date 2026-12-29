# Maintainer: Jonas Leder <info@jonasled.de>
pkgname=tscircuit
pkgver=0.0.3393
pkgrel=1
pkgdesc="Create electronic circuits, schematics and PCBs with React and TypeScript (tsci CLI)"
arch=('x86_64')
url="https://github.com/tscircuit/tscircuit"
license=('MIT')
depends=('bun')
makedepends=('npm')
options=(!strip !debug)
source=("https://registry.npmjs.org/${pkgname}/-/${pkgname}-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('e0142818e7a0e115d8a941a1fa7a3c7eeaf9d57123ce3c06c66067b855422778')

package() {
    npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"

    install -Dm644 "${pkgdir}/usr/lib/node_modules/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
