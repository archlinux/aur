# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dotenv-diff
pkgver=3.6.2
pkgrel=1
pkgdesc="Check .env files against environment variable usage in a codebase"
arch=('any')
url="https://github.com/Chrilleweb/dotenv-diff"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/dotenv-diff/-/dotenv-diff-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('e462046e58d432ea33ec3884647817a57347d8841365a44e4027187cba730393')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/dotenv-diff/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
