# Maintainer: Rohit Goswami (HaoZeke) <rohit.goswami@aol.com>

pkgname=python-vesin
_name=vesin
pkgver=0.6.3
pkgrel=1
pkgdesc='Computing neighbor lists for atomistic systems'
arch=('x86_64')
url='https://github.com/Luthaf/vesin'
license=('BSD-3-Clause')
depends=('python' 'python-numpy')
# pyproject build-system requires the PyPI 'cmake' package (no Arch python-cmake).
# Use an isolated build so PEP 517 installs that wheel; system cmake remains for the
# native compile invoked by setup.py.
makedepends=(
  'cmake'
  'ninja'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
options=('!debug')
# LICENSE vendored from https://raw.githubusercontent.com/Luthaf/vesin/v0.6.3/LICENSE
# (PyPI sdist omits the license file).
source=(
  "https://files.pythonhosted.org/packages/4f/89/9f1c6f1caefc360121106a869c511e0138941c4b57fa4658d6831f07018a/${_name}-${pkgver}.tar.gz"
  'LICENSE'
)
sha256sums=(
  'd3376f4a4af1edc4fb098c548d3e82d371e3dcba23d6a9a0552006238dc04c50'
  '3065635f92849ffbb816a3580afa7cbc2f3fcc3a9917ef9a8050361128a9d49b'
)

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
