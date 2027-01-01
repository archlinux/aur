# Maintainer: André Kugland <kugland@gmail.com>

pkgname=abnt2-ext
_reponame=abnt2ext
pkgver=3.3.0
pkgrel=1
pkgdesc="ABNT2 extended keyboard"
arch=(any)
url="https://github.com/kugland/$_reponame"
license=('GPL-2.0-or-later')
depends=(
    'kbd'
    'xkeyboard-config'
    'python'
    'python-lxml'
)
source=(
    "$_reponame-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    'patch_evdev.py'
    'abnt2-patch-evdev.hook'
)
sha256sums=('9f87a5f906e6fa0d998e5ffe2fd8f0eef671d5ac6f3059a6bd91adccee1a4b7f'
            '74194d63c9bde72e8cd9a4c05d2711cda99a2208bc0ce43b0d6973aaae5edee3'
            'cc2b039de1cf0f6e179a3fdb9c6c9959626e9378343388aadf63e05a3f2fc93a')
install=abnt2-ext.install

package() {
  install -D -m 644 patch_evdev.py "$pkgdir/usr/share/abnt2-ext/patch_evdev.py"
  install -D -m 644 abnt2-patch-evdev.hook "$pkgdir/usr/share/libalpm/hooks/abnt2-patch-evdev.hook"

  cd "$_reponame-$pkgver"

  # /usr/share/X11/xkb is a symlink to this directory, and pacman does not
  # install files through symlinks.
  install -D -m 644 abnt2ext "$pkgdir/usr/share/xkeyboard-config-2/symbols/abnt2ext"

  # Console maps, with a normal Caps Lock and with Caps Lock as Control
  local keymaps="$pkgdir/usr/share/kbd/keymaps/i386/qwerty"
  install -D -m 644 abnt2ext.map "$keymaps/abnt2ext.map"
  { cat abnt2ext.map; echo "keycode 58 = Control"; } > "$keymaps/abnt2ext-caps-ctrl.map"
  chmod 644 "$keymaps/abnt2ext-caps-ctrl.map"
}
