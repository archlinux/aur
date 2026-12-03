# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=czg
pkgver=1.14.1
pkgrel=1
pkgdesc="Interactive Commitizen CLI for writing conventional commit messages"
arch=('any')
url="https://github.com/Zhengqbbb/cz-git"
license=('MIT')
depends=('git' 'nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/czg/-/czg-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('13eb12d5e454426e61d56920c75a537c9510a9eb20e8d6ecb41c757883d28d62')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/czg/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
