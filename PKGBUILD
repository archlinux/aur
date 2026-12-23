# Maintainer: buffmio <39292816+buffmio at users dot noreply dot github dot com>
_pkgname=elan-haptic-control
pkgname=${_pkgname}-bin
pkgver=0.1.10
pkgrel=1
_release=2
pkgdesc="Adjust ELAN touchpad haptics, click pressure and TrackPoint buttons on ThinkPad Z13 Gen 1"
arch=('x86_64')
url="https://github.com/buffmio/${_pkgname}"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'glib2' 'gtk4' 'libadwaita' 'polkit' 'systemd')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${url}/releases/download/v${pkgver}-${_release}/${_pkgname}-${pkgver}-${_release}-x86_64.pkg.tar.zst")
sha256sums=('ee5589a5e02002a2855619df69dd8da77eb1c75891199c8b633031aec5afbfe5')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
    mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
