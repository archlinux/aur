# Maintainer: Jonas Leder <info@jonasled.de>
pkgname=tscircuit
pkgver=0.0.3399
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
sha256sums=('373a19c0e9ba4c13e565e61eeb0bc67a2ca46ef06497ab4ec12f889f0373bea0')

package() {
    npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"

    install -Dm644 "${pkgdir}/usr/lib/node_modules/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
