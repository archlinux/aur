# Maintainer: StuartW-Source

pkgname=mouseforge
pkgver=1.1.0
pkgrel=1
pkgdesc="Configure any mouse on Linux: DPI, polling rate, lighting, sensitivity, button remapping, macros and per-app profiles"
arch=('any')
url="https://github.com/StuartW-Source/mouseforge"
license=('GPL-3.0-or-later')
depends=('python' 'python-pyqt6' 'qt6-svg' 'python-evdev' 'python-gobject' 'hicolor-icon-theme')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('libratbag: hardware settings for Logitech, ASUS ROG, Roccat, many SteelSeries and older Glorious mice'
            'openrazer-daemon: hardware settings for Razer mice (add your user to the openrazer group)'
            'rivalcfg: hardware settings for SteelSeries mice'
            'solaar: hardware settings for Logitech MX, M-series and other mice libratbag lacks'
            'libnotify: notifications for profile switches and low battery'
            'xorg-xprop: per-app profiles on X11 desktops')
install=mouseforge.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2d1753724ef6f5fe56b9d66fb6952ddff3c36db54e25bb8815841d53f8393246')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver/tests"
  # suites that need neither input devices nor a desktop session
  python test_rivalcfg.py
  python test_desktops.py
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 data/mouseforge-remap.service "$pkgdir/usr/lib/systemd/user/mouseforge-remap.service"
  install -Dm644 data/70-mouseforge.rules "$pkgdir/usr/lib/udev/rules.d/70-mouseforge.rules"
  install -Dm644 data/mouseforge.desktop "$pkgdir/usr/share/applications/mouseforge.desktop"
  install -Dm644 mouseforge/gui/mouseforge.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/mouseforge.svg"
  install -Dm644 data/io.github.stuartw_source.mouseforge.metainfo.xml \
    "$pkgdir/usr/share/metainfo/io.github.stuartw_source.mouseforge.metainfo.xml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
