# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=faf-cli
_npmname=faf-cli
pkgver=8.14.0
pkgrel=1
pkgdesc="Write and maintain context files for AI coding agents"
arch=('any')
url="https://github.com/wolfe-jam/faf-cli"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/faf-cli-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('dab410c0f479b1782cb2a9bc18043b467b8046c0f3bb1e276f4d1594fc8fd5c5')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/${_npmname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
