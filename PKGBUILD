# Maintainer: athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=kcircle
pkgver=3.0.0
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
sha256sums=('b57c16fd001debae4511237ec668d61c122ea4a3b13e3bf2c749f017d712d685')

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
