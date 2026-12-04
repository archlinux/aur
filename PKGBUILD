# Maintainer: Rohit Goswami (HaoZeke) <rohit.goswami@aol.com>

pkgname=python-readcon
_name=readcon
pkgver=0.23.2
pkgrel=1
pkgdesc='Python bindings for readcon-core CON/convel file parser'
arch=('x86_64')
url='https://github.com/lode-org/readcon-core'
license=('MIT')
depends=('python')
makedepends=(
  'cmake'
  'python-build'
  'python-installer'
  'python-maturin'
  'python-wheel'
  'rust'
)
# The native extension requires the mimalloc symbols at import time.
options=('!debug' '!strip' '!lto')
source=("https://files.pythonhosted.org/packages/82/38/bc3d636d6f289038e6f52019ec9c302dac07c587d9cbfb2a8da629439ca0/${_name}-${pkgver}.tar.gz")
sha256sums=('7dafa4ef4c661a0f7ede16ea448a88c63d671ca2223d546073d5012ad0f4c1e7')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
