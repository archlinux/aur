# Maintainer: imamyr <imamyabunaiya13@gmail.com>
# Source: https://github.com/xcvbn13/ak870-linux
# For a new release: bump pkgver, tag it, then refresh the checksum with
#   makepkg -g -f -p PKGBUILD
# and regenerate .SRCINFO.

pkgname=ajazz-ak870-keyboard-driver
pkgver=1.0.3
pkgrel=1
pkgdesc="AJAZZ AK870 RGB Keyboard Driver — control panel for the AK870 / AKM870 MAX keyboard and LCD"
arch=('any')
_github=xcvbn13
_repo=ak870-linux
url="https://github.com/$_github/$_repo"
license=('MIT')
depends=('python' 'gtk4' 'libadwaita' 'python-gobject')
optdepends=('python-pillow: LCD image and GIF upload'
            'chromium: browser-window fallback (ak870 desktop)')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::https://github.com/$_github/$_repo/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('22f4a1612664a21078b842b0d3ee0bb894f98a0bbc0960dfcff58f0b40569401')

check() {
  cd "$_repo-$pkgver"
  python3 -m py_compile ak870.py ak870_native.py macro.py
  python3 test_ak870.py
}

package() {
  cd "$_repo-$pkgver"
  local datadir="$pkgdir/usr/share/$pkgname"
  install -d "$datadir/web" \
    "$pkgdir/usr/bin" \
    "$pkgdir/usr/share/applications" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps" \
    "$pkgdir/usr/lib/udev/rules.d" \
    "$pkgdir/usr/share/licenses/$pkgname"

  install -m644 ak870.py ak870_native.py macro.py layout.xml README.md "$datadir/"
  install -m644 web/index.html web/icon.svg "$datadir/web/"
  install -m755 packaging/ak870.sh "$pkgdir/usr/bin/ak870"
  install -m644 packaging/ajazz-ak870-keyboard-driver.desktop \
    "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -m644 packaging/ajazz-ak870-keyboard-driver-256.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
  install -m644 packaging/ajazz-ak870-keyboard-driver-512.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
  install -m644 udev/99-ajazz-ak870.rules \
    "$pkgdir/usr/lib/udev/rules.d/99-ajazz-ak870.rules"
  install -m644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
