# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sea-trader
_npmname=ctrader
pkgver=3.2.1
pkgrel=1
pkgdesc="Terminal trading game inspired by Taipan!"
arch=('any')
url="https://github.com/zyishai/sea-trader"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/ctrader-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('7ca1838563c77c73b16c0173e8ac82abc9e848d45938b4f0bdb5fd78dc1ec163')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/${_npmname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
