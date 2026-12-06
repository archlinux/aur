# Maintainer: athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=kcircle
pkgver=0.3.1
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
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('380149e4a2bcb918168098bc64dd604361966701b827fb117f0bb0b8e53729f2')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  # Shared-data in the wheel puts the desktop entry and icon under /usr/share
  # when installed with python-installer.
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
