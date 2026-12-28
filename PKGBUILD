# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=czg
pkgver=1.14.2
pkgrel=1
pkgdesc="Interactive Commitizen CLI for writing conventional commit messages"
arch=('any')
url="https://github.com/Zhengqbbb/cz-git"
license=('MIT')
depends=('git' 'nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/czg/-/czg-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('984b93afdb70de23d5eb70a8472992cfb8e690729664ad1f1b3e3d263fa185ed')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/czg/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
