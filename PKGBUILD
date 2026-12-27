# Maintainer: yznnyz <yzniu1@gmail.com>
# Contributor: Butui Hu <hot123tea123@gmail.com>
pkgname=python-ml-collections
_name=ml_collections
pkgver=1.1.0
pkgrel=1
pkgdesc='Python collections designed for machine learning use cases (ConfigDict, config flags)'
arch=('any')
url='https://github.com/google/ml_collections'
license=('Apache-2.0')
depends=('python' 'python-absl' 'python-yaml')
makedepends=('python-build' 'python-flit-core' 'python-installer')
checkdepends=('python-pytest')
source=("${_name}-${pkgver}.tar.gz::https://github.com/google/ml_collections/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('b23acfae296c61911b1b6cd7cba8e284b69822aaec96ab651771cbccbfbc05e4')

build() {
  cd "${_name}-${pkgver}"
  # Through the sdist, as upstream releases it: that leaves the unit tests out.
  # Upstream asks for flit_core < 4; it builds with 4 as well.
  python -m build --no-isolation --skip-dependency-check
}

check() {
  cd "${_name}-${pkgver}"
  # One at a time: they define the same absl flags
  local t tests
  mapfile -t tests < <(find ml_collections -name '*_test.py')
  for t in "${tests[@]}"; do python -m pytest "$t"; done
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
