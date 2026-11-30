# Contributor: Hector Mtz-Seara (hseara#at#gmail#com)

pkgname=python-griddataformats
_name=griddataformats
pkgver=1.2.0
pkgrel=1
pkgdesc='Reading and writing of data on regular grids in Python'
url='https://github.com/MDAnalysis/GridDataFormats'
license=('LGPL-3.0-or-later')
arch=('any')
depends=('python' 'python-numpy' 'python-scipy' 'python-mrcfile')
optdepends=('openvdb: OpenVDB volumetric data export')
makedepends=('python-build' 'python-installer' 'python-setuptools'
             'python-versioningit' 'python-wheel')
checkdepends=('python-pytest' 'openvdb')
options=('!strip' '!debug')
source=("https://files.pythonhosted.org/packages/source/g/${_name}/${_name}-${pkgver}.tar.gz")
sha256sums=('6aec0c1cebf4373b5f59adc8f35a79037ab2ed970cae8f0eb1924724884fc45d')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  python -m pytest gridData/tests
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
