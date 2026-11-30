# Maintainer: Hector Mtz-Seara (hseara#at#gmail#com)

pkgname=python-mrcfile
_name=mrcfile
pkgver=1.5.4
pkgrel=1
pkgdesc='Python library for reading and writing MRC2014 files'
arch=('any')
url='https://github.com/ccpem/mrcfile'
license=('BSD-3-Clause')
depends=('python' 'python-numpy')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("https://files.pythonhosted.org/packages/source/m/${_name}/${_name}-${pkgver}.tar.gz"
        'support-numpy-2.5.patch')
sha256sums=('8fa9eb2e237d87d99b301c61bf02854dd85a451db25eefcbe142c09b36d8d601'
            'e5e522e2cf4d84ee826a80ec475733e0606b23c210459ad1f3d6b0c569bbc92a')

prepare() {
  cd "$_name-$pkgver"
  # NumPy 2.5 compatibility (upstream PR #76, openSUSE backport).
  patch --batch --forward --fuzz=0 -p1 -i "$srcdir/support-numpy-2.5.patch"
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  # Known NumPy 2.4 compatibility issue: upstream issue #73.
  python -m pytest -v tests \
    -k 'not test_data_transposed_in_place_is_written_without_errors'
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
