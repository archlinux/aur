# Maintainer: Mike Pento <mjpento@gmail.com>

pkgbase="mailchecker"
pkgname=("python-mailchecker")
_pkgname="mailchecker"
pkgver="6.0.21"
pkgrel="1"
pkgdesc='Cross-language email validation. Backed by a database of over 30 000 throwable email domains.'
arch=('any')
url='https://github.com/FGRibreau/mailchecker/'
license=('MIT')
source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('d0a0a9cb74180c8c11eb39ce77f997f9454821d7406ffb6eaa15a32c5ccc140f')
depends=('python')
makedepends=(
    'python-setuptools'
    'npm'
    'python-installer'
    'python-build'
)

build() {
  msg "Generate List"
  cd "$srcdir/${_pkgname}-${pkgver}"
  npm install && npm audit fix && npm run build

  msg "Building Python 3"
  cd "$srcdir/${_pkgname}-${pkgver}/platform/python"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/${_pkgname}-${pkgver}/platform/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
  cd "$srcdir/${_pkgname}-${pkgver}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/python-mailchecker/LICENSE.txt"
}

