# Maintainer: Jonas Leder <info@jonasled.de>
pkgname=tscircuit
pkgver=0.0.3395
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
sha256sums=('f77f7265c5c7de86fd6d38a59fd15b5370e0ba4a88a534623c90c6573d00ef67')

package() {
    npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"

    install -Dm644 "${pkgdir}/usr/lib/node_modules/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
