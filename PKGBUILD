# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=faf-cli
_npmname=faf-cli
pkgver=8.20.0
pkgrel=1
pkgdesc="Write and maintain context files for AI coding agents"
arch=('any')
url="https://github.com/wolfe-jam/faf-cli"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/faf-cli-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('120d54a1e6086a38d829f6f731433e62aa5b876590c74802dc0ce414f830d592')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/${_npmname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
