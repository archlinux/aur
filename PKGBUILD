# Maintainer: athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=kcircle
pkgver=0.3.2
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
sha256sums=('92776699eeb1ffc8f0937d87ad1ef20a2a5b328339edc7385d30533afc5723c6')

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
