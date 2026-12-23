# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Aseem Athale <athaleaseem@gmail.com>

_name=varname
pkgname=python-varname
pkgver=1.1.0
pkgrel=1
pkgdesc="A Python library to retrieve variable names from functions or classes"
arch=('any')
url="https://github.com/pwwang/${pkgname}"
license=('MIT')
depends=('python' 'python-executing' 'python-typing_extensions')
optdepends=('python-pure-eval' 'python-asttokens')
checkdepends=('python-pytest' 'python-pytest-cov' 'python-pure-eval' 'python-asttokens')
makedepends=('python-setuptools' 'python-build' 'python-installer' 'python-wheel' 'python-poetry')

source=("$pkgname-$pkgver.tar.gz"::${url}/archive/refs/tags/${pkgver}.tar.gz)
b2sums=('adf2d193d302b1f1df51420cd54796656615c28d2d41f868ac685de69b4a863491ef9937c0038044b30556e1013bf2789e73e7dee8e51b063fc9e5896e6d8a45')

build() {
  cd "${pkgname}-${pkgver}"
  ## skip dependency check because of pinned deps
  python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
  cd "${pkgname}-${pkgver}"
  pytest
}

package() {
  cd "${pkgname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

