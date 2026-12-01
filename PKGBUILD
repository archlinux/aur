# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=np
pkgver=12.1.1
pkgrel=1
pkgdesc="Interactive helper for publishing npm packages"
arch=('any')
url="https://github.com/sindresorhus/np"
license=('MIT')
depends=('git' 'nodejs' 'npm')
optdepends=('xsel: clipboard support on X11')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/np/-/np-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('d813fdf48fe61b9d44f0138db1b66479a14d408a0d03a4be4cb87d990a2eb239')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  rm -r "${pkgdir}/usr/lib/node_modules/np/node_modules/clipboardy/fallbacks"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/np/license" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
