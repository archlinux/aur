# Maintainer: svan71 <Keystone.osk@gmail.com>

pkgname=keystone-osk
pkgver=0.10.0
pkgrel=1
pkgdesc="Practical on-screen keyboard for Linux desktops"
arch=('any')
url="https://github.com/svan71/keystone-osk"
license=('GPL-3.0-or-later')
depends=('python' 'pyside6' 'hicolor-icon-theme')
optdepends=('gnome-shell-extension-appindicator: top-bar tray icon on GNOME')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2e698b0fa862e22b4371d34a3426ea79e06202100870e4d8ce0dc13075f1195d')

build() {
  cd "$srcdir/$pkgname-$pkgver/source"
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/$pkgname-$pkgver/source"
  QT_QPA_PLATFORM=offscreen python -m pytest -q
}

package() {
  cd "$srcdir/$pkgname-$pkgver"

  python -m installer --destdir="$pkgdir" source/dist/*.whl

  install -Dm644 source/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 live-install/applications/keystone-osk.desktop \
    "$pkgdir/usr/share/applications/keystone-osk.desktop"
  install -Dm644 live-install/icons/hicolor/256x256/apps/keystone.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/keystone.png"
  install -Dm644 live-install/icons/hicolor/256x256/apps/keystone-transparent.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/keystone-transparent.png"
  install -Dm644 packaging/io.github.svan71.keystone-osk.metainfo.xml \
    "$pkgdir/usr/share/metainfo/io.github.svan71.keystone-osk.metainfo.xml"
  install -Dm644 packaging/70-keystone-osk-uinput.rules \
    "$pkgdir/usr/lib/udev/rules.d/70-keystone-osk-uinput.rules"
}
