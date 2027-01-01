# Maintainer: Jonas Leder <info@jonasled.de>
pkgname=tscircuit
pkgver=0.0.3398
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
sha256sums=('1b4470fb1e2dc778ebf13506ce1080b6e78ba1d39c5c8b684eb07095b9862f35')

package() {
    npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"

    install -Dm644 "${pkgdir}/usr/lib/node_modules/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
