# Maintainer: Marcus Hoffmann <bubu@bubu1.eu>

pkgname=python-pwclient
pkgver=2.11.0
pkgrel=1
pkgdesc="The command-line client for the Patchwork patch tracking tool"
arch=('any')
url="https://github.com/getpatchwork/pwclient"
license=('GPL-2.0-or-later')
depends=('python')
makedepends=('git' 'python-build' 'python-installer' 'python-pbr' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("${pkgname}::git+${url}.git#tag=${pkgver}")
sha256sums=('d198ed9bd16112427cf373626684de7b0adc9b5681641f7db691ac350e01fe9d')

build() {
  cd "${pkgname}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${pkgname}"
  python -m pytest -vv
}

package() {
  cd "${pkgname}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
  install -Dm644 man/pwclient.1 "${pkgdir}/usr/share/man/man1/pwclient.1"
}
