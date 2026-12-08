# Maintainer: vaishnav <vaishnav.sabari.girish@gmail.com>

pkgname=wattpdl
_name=wattpdl
pkgver=2.0.4
pkgrel=1
pkgdesc='Download Wattpad stories as offline .txt/.docx/.epub/.md/.pdf files with a Rich CLI'
arch=('any')
url='https://github.com/nekonaru/wattpdl'
license=('MIT')
depends=(
  'python'
  'python-requests'
  'python-rich'
  'python-docx'
  'python-ebooklib'
  'python-reportlab'
  'python-pillow'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=(
  'python-pytest'
  'python-responses'
)
source=("${_name}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
# Run `updpkgsums` to fill this in after editing pkgver
sha256sums=('284f2bef061f0aedc11595a74270c4aa9462c7905c8c7cbce7b3e6c2c90a7fdf')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_name}-${pkgver}"
  PYTHONPATH=src python -m pytest tests/ -v \
    --ignore=tests/test_wave3.py \
    -k "not SecretScanHook"
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
