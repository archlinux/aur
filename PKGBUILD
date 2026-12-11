# Maintainer: dekart811 <mail@dekart811.net>
#
# Firefox 162 locks the Nova design prefs to true. This package uses
# Mozilla AutoConfig to lock them to false instead; removing it brings
# Firefox's own locks (and Nova) back. Method from:
# https://piunikaweb.com/2026/12/09/disable-firefox-nova-autoconfig-unlock-toggle/

pkgname=firefox-disable-nova
pkgver=1.1.0
pkgrel=1
pkgdesc="Turns off the Firefox Nova design, new tab page included, by locking its prefs to false (AutoConfig)"
arch=('any')
url="https://aur.archlinux.org/packages/$pkgname"
license=('0BSD')
depends=('firefox>=162')  # 162 is the first release that locks the Nova prefs
install=$pkgname.install
source=('disable-nova.js'
        'disable-nova.cfg'
        'LICENSE')
sha256sums=('9b2b3d584c18d2752ba217a5b7e5534cbc1cfb8a4afd463827617ae14f30c317'
            '5a3011186795ab5e6680a66fd71a2a0a6766f33475cca107b0838e82cb9999f0'
            '3485b1b0e916424ccc50cf43996bbadfe8b0e9627e19b218e07b0ae715623e23')

package() {
  install -Dm644 disable-nova.js  "$pkgdir/usr/lib/firefox/defaults/pref/disable-nova.js"
  install -Dm644 disable-nova.cfg "$pkgdir/usr/lib/firefox/disable-nova.cfg"
  install -Dm644 LICENSE          "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
