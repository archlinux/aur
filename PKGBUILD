# Maintainer: athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=kcircle
pkgver=0.3.4
pkgrel=1
pkgdesc='Circle to Search for KDE Plasma on Wayland: search anything on screen'
arch=('any')
url='https://github.com/athulkrishna2015/kcircle'
license=('MIT')
depends=(
  'python'
  'python-pyqt6'
  'python-pyqt6-webengine'
  'python-pillow'
  'python-chrome-lens-py'
  'qt6-wayland'
  'spectacle'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-hatchling'
  'python-wheel'
)
optdepends=(
  'python-zxing-cpp: QR code and barcode decoding'
)
# The workflow-built sdist release asset (stable bytes), not GitHub's
# generated source archive, whose compression has changed underfoot before.
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('4c65d3faffd53dce74a1481f7bcae2a31857d5c1322b45a2f45897920f12d15a')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  # Shared-data in the wheel puts the desktop entry and icon under /usr/share
  # when installed with python-installer.
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  QT_QPA_PLATFORM=offscreen python tests/test_matrix.py
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
