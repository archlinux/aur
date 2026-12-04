# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=updates
_npmname=updates
pkgver=20.1.0
pkgrel=1
pkgdesc="Update npm, uv, cargo, go, docker and Actions dependencies"
arch=('any')
url="https://github.com/silverwind/updates"
license=('BSD-2-Clause')
depends=('nodejs')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/updates-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('221ee66b2c4e5abef8156ebf60c602d3c3e62e67094ea90e71ad4384ba70b563')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/${_npmname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
