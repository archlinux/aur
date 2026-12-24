# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fast-anything-bin
_npmname=@el4cteo/fast-anything
pkgver=4.0.1
pkgrel=1
pkgdesc="Find what is slow in a command, test fixes in private copies and produce a verified patch"
arch=('x86_64' 'aarch64')
url="https://github.com/EL4CTEO/fast-anything"
license=('MIT OR Apache-2.0')
depends=('git' 'glibc' 'libgcc' 'nodejs>=24.14')
makedepends=('npm')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/fast-anything-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('872c19bcc41b190e322395f5617708cceeae536ea0e05220252b1ef071d4fc2f')

package() {
  npm install -g --cache "${srcdir}/npm-cache" --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"
  find "${pkgdir}/usr" -type d -exec chmod 755 {} +
  chown -R root:root "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/lib/node_modules/${_npmname}"/LICENSE-{MIT,APACHE} -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
