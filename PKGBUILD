# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=python-coherent-licensed
_name=coherent_licensed
pkgver=0.5.2
pkgrel=1
pkgdesc="library built for coherent.build and skeleton projects to inject a license file at build time to reflect the license declared in the License Expression."
arch=('any')
url='https://github.com/jaraco/configparser/'
license=('MIT')
depends=(
  'python'
  'python-flit-core'
)

makedepends=(
  'python-build'
  'python-installer'
  'python-wheel'
)

source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name//-/_}/${_name//-/_}-${pkgver}.tar.gz")

sha256sums=('d8071403ce742d3ac3592ddc4fb7057a46caffb415b928b4d52802e5f208416d')

prepare() {
  cd "${srcdir}/${_name}-${pkgver}"
  sed -i s/'flit-core >=3.11, <4'/'flit-core >=3.11'/ pyproject.toml
}

build() {
    cd $_name-${pkgver}
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-${pkgver}
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
