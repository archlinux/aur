# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Butui Hu <hot123tea123@gmail.com>

_pkgname=camelot
pkgname="python-${_pkgname}"
pkgver=2.3.0
pkgrel=1
pkgdesc='A Python library to extract tabular data from PDFs'
arch=('any')
url="https://github.com/camelot-dev/${_pkgname}"
license=('MIT')
depends=(
  ghostscript
  python-chardet
  python-click
  python-matplotlib
  python-numpy
  python-opencv
  python-openpyxl
  python-pandas
  python-pdfminer
  python-pypdf
  python-tabulate
  python-pypdfium2
  tk
)
makedepends=(
  python-build
  python-installer
  python-setuptools
  python-setuptools-scm
  python-wheel
)

source=("${_pkgname}-${pkgver}.tar.gz::$url/archive/v${pkgver}.tar.gz")
sha512sums=('c0fcacd11f8be22ce872c3b7208cf0069a98ee8d5cf280c0196e1229a51fd8ea9669ce6bab9e023976bfa3cb6c2976f7e44f142b2a25981a529ee3630b56f01c')

build() {
  cd "${_pkgname}-${pkgver}"
  SETUPTOOLS_SCM_PRETEND_VERSION=${pkgver} \
    python -m build --wheel --no-isolation
}

package() {
  cd "${_pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
# vim:set ts=2 sw=2 et:
