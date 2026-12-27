# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=cordial-bluetooth-bin
pkgver=0.11.3
pkgrel=1
pkgdesc='Desktop, terminal, and command-line manager for Cordial Bluetooth adapters'
url='https://github.com/ryanpetris/cordial'
arch=('x86_64')
license=('MIT')
depends=(
    'adwaita-icon-theme'
    'cairo'
    'dconf'
    'glib2>=2.88'
    'glibc>=2.43'
    'gtk4>=4.22'
    'hicolor-icon-theme'
    'libadwaita>=1.9'
    'libgcc'
    'librsvg'
    'pango'
    'systemd'
    'systemd-libs'
)
provides=("cordial-bluetooth=$pkgver")
conflicts=('cordial-bluetooth' 'cordial')
options=('!strip' '!debug')
_archive="cordial-$pkgver-1-x86_64.pkg.tar.zst"
source=("$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
b2sums=('73238f3ead085643bde947acb29b8a595407a4d559a3317e75a1aa877b170b27dda8a780b106fe54ea2126346cbc78025a7e1ef0f600ffdc781eff68eeaa8ca3')

package() {
    bsdtar -xpf "$_archive" -C "$pkgdir" usr
    mv "$pkgdir/usr/share/licenses/cordial" "$pkgdir/usr/share/licenses/$pkgname"
}
