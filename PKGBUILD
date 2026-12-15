# Maintainer: Antonio Bartalesi <antonio.bartalesi@gmail.com>

_name=taurus_pyqtgraph
pkgname=python-taurus-pyqtgraph
pkgver=0.10.0
pkgrel=1
pkgdesc="Taurus extension providing pyqtgraph-based widgets"
arch=("any")
url="https://gitlab.com/taurus-org/${_name}"
license=("LGPL-3.0-or-later")
depends=(python python-pyqtgraph python-taurus python-click python-numpy python-lxml python-ply)
optdepends=(
  "python-pyhdbpp: Plotting data from the HDB++ archiver"
  "python-h5py: HDF5 export of trends"
)
makedepends=(python-build python-installer python-setuptools)
source=("${_name}-${pkgver}.tar.gz::https://gitlab.com/taurus-org/${_name}/-/archive/${pkgver}/${_name}-${pkgver}.tar.gz")
sha256sums=('42cdfb1aa304935af813904e340086cbe07af0e0492b978f5acd032e912ceba4')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
