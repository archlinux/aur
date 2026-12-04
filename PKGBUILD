# Maintainer: Rohit Goswami (HaoZeke) <rohit.goswami@aol.com>

pkgname=python-readcon-db
_name=readcon_db
pkgver=0.2.5
pkgrel=1
pkgdesc='Mmap CON corpus store (LMDB/Heed) with xxHash exact match'
arch=('x86_64')
url='https://github.com/lode-org/readcon-db'
license=('MIT')
depends=('python' 'python-readcon>=0.23' 'python-readcon<0.24')
makedepends=(
  'cmake'
  'python-build'
  'python-installer'
  'python-maturin'
  'python-wheel'
  'rust'
)
options=('!debug' '!strip' '!lto')
source=("https://files.pythonhosted.org/packages/eb/75/5aa0dd1403da1786356641efc1c37a173d45e21b3992caed8e1ba9cab179/${_name}-${pkgver}.tar.gz")
sha256sums=('e30a43822f9edebe85553fc955ed16da111b25f4a56bda430163ce617ffc5c6b')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
