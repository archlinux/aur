# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Aseem Athale <athaleaseem@gmail.com>

_name=varname
pkgname=python-varname
pkgver=1.1.3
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
b2sums=('514bb81cebf10db4c4cd81c1bab56fe6d622810fc79b21f0d9c070e770b8ac6e1f5aa134c6e58a58c86b891bbfdaa1e0b1fcffc8dba9359e62a8adf2776eb8bf')

build() {
  cd "${pkgname}-${pkgver}"
  ## skip dependency check because of pinned deps
  python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
  cd "${pkgname}-${pkgver}"

  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest
}

package() {
  cd "${pkgname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

