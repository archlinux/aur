# Maintainer: Tu Nombre <tu@email>
pkgname=python-flasgger
pkgver=0.9.7.1
pkgrel=1
pkgdesc="Swagger UI for Flask"
arch=('any')
url="https://github.com/flasgger/flasgger"
license=('MIT')
depends=('python-flask' 'python-yaml' 'python-jsonschema' 'python-mistune' 'python-six' 'python-packaging')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/8a/e4/05e80adeadc39f171b51bd29b24a6d9838127f3aaa1b07c1501e662a8cee/flasgger-${pkgver}.tar.gz")
sha256sums=('ca098e10bfbb12f047acc6299cc70a33851943a746e550d86e65e60d4df245fb')

prepare() {
  cd "flasgger-${pkgver}"
  # Sustituye pkg_resources por importlib.metadata (pkg_resources está obsoleto y no lo provee python-setuptools en Arch)
  sed -i \
    -e "s/import pkg_resources  # noqa/from importlib.metadata import version as _dist_version  # noqa/" \
    -e "s/v_str = pkg_resources.get_distribution('flask').version  # noqa/v_str = _dist_version('flask')  # noqa/" \
    flasgger/compatible.py
  ! grep -q pkg_resources flasgger/compatible.py
}

build() {
  cd "flasgger-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "flasgger-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
