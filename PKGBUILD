# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=faf-cli
_npmname=faf-cli
pkgver=8.15.0
pkgrel=1
pkgdesc="Write and maintain context files for AI coding agents"
arch=('any')
url="https://github.com/wolfe-jam/faf-cli"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/faf-cli-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('b649046ab2f2c01f2b1b74569bbf0b7e3bd1ce50d9b06a2b11e3471b5e3cb40d')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/${_npmname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
