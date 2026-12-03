# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=del-cli
pkgver=8.0.1
pkgrel=1
pkgdesc="Delete files and directories with glob patterns"
arch=('any')
url="https://github.com/sindresorhus/del-cli"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/del-cli/-/del-cli-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('1c0853c25ad793601497e8d9aeb7e00985f25415968af5b27bc3e5fab03a553f')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/del-cli/license" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
