# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=confluence-cli
_npmname=confluence-cli
pkgver=2.31.6
pkgrel=1
pkgdesc="Command-line interface for Atlassian Confluence"
arch=('any')
url="https://github.com/pchuri/confluence-cli"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/confluence-cli-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('25c8cf90ff95cd115cb7ae2011b74bec4a26e139192b971e90a6bfd56810eddf')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/${_npmname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
