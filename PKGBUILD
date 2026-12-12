# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Butui Hu <hot123tea123@gmail.com>

_pkgname=camelot
pkgname="python-${_pkgname}"
pkgver=2.2.0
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
sha512sums=('047d5723a76c018a7484ba9d763f803980e6fd530001920625a88f4148f6e2a31edbdd1d601df8f13010aabc4b28196a5fcb1ed2701188928f028efd6617dca3')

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
