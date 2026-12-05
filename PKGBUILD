# Maintainer: imamyr <imamyabunaiya13@gmail.com>
# Source: https://github.com/xcvbn13/ak870-linux
# For a new release: bump pkgver, tag it, then refresh the checksum with
#   makepkg -g -f -p PKGBUILD
# and regenerate .SRCINFO.

pkgname=ak870-linux
pkgver=1.0.0
pkgrel=1
pkgdesc="Control panel for the AJAZZ AK870 / AKM870 MAX keyboard and LCD"
arch=('any')
_github=xcvbn13
url="https://github.com/$_github/$pkgname"
license=('MIT')
depends=('python' 'gtk4' 'libadwaita' 'python-gobject')
optdepends=('python-pillow: LCD image and GIF upload'
            'chromium: browser-window fallback (ak870 desktop)')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::https://github.com/$_github/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b034e9490fe15fa08e9ebb0c5d7593dd6745228da3665cf6b12998c80f6e168b')

check() {
  cd "$pkgname-$pkgver"
  python3 -m py_compile ak870.py ak870_native.py macro.py
  python3 test_ak870.py
}

package() {
  cd "$pkgname-$pkgver"
  local datadir="$pkgdir/usr/share/$pkgname"
  install -d "$datadir/web" \
    "$pkgdir/usr/bin" \
    "$pkgdir/usr/share/applications" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps" \
    "$pkgdir/usr/lib/udev/rules.d" \
    "$pkgdir/usr/share/licenses/$pkgname"

  install -m644 ak870.py ak870_native.py macro.py layout.xml README.md "$datadir/"
  install -m644 web/index.html web/icon.svg "$datadir/web/"
  install -m755 packaging/ak870.sh "$pkgdir/usr/bin/ak870"
  install -m644 packaging/ak870.desktop \
    "$pkgdir/usr/share/applications/ak870.desktop"
  install -m644 packaging/ak870.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/ak870.svg"
  install -m644 udev/99-ajazz-ak870.rules \
    "$pkgdir/usr/lib/udev/rules.d/99-ajazz-ak870.rules"
  install -m644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
