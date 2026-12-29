# Maintainer: athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=kcircle
pkgver=2.0.0
pkgrel=1
pkgdesc='Circle to Search for Linux (KDE, GNOME, Wayland, X11): search anything on screen'
arch=('any')
url='https://github.com/athulkrishna2015/kcircle'
license=('MIT')
depends=(
  'python'
  'python-pyqt6'
  'python-pyqt6-webengine'
  'python-pillow'
  'python-chrome-lens-py'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-hatchling'
  'python-wheel'
)
optdepends=(
  'qt6-wayland: native Wayland overlay support'
  'spectacle: screenshot capture on KDE Plasma'
  'gnome-screenshot: screenshot capture on GNOME / Cinnamon'
  'grim: screenshot capture on Sway / Hyprland / wlroots'
  'xfce4-screenshooter: screenshot capture on XFCE'
  'scrot: screenshot capture on X11'
  'maim: screenshot capture on X11'
  'python-zxing-cpp: QR code and barcode decoding'
)
# The workflow-built sdist release asset (stable bytes), not GitHub's
# generated source archive, whose compression has changed underfoot before.
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('c4f77769fc1bec1001f807591260699aa4c972b17a4ce5928fc45ce7b400884a')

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
