# Maintainer: sodahub-org <https://github.com/sodahub-org/sodam>
pkgname=sodam-bin
pkgver=0.4.2
pkgrel=1
pkgdesc='Native Qishui Music desktop client built with GPUI (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/sodahub-org/sodam'
license=('AGPL-3.0-or-later')
depends=('alsa-lib' 'dbus' 'fontconfig' 'freetype2' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb')
provides=('sodam')
conflicts=('sodam')
options=('!strip' '!debug')
source_x86_64=("https://github.com/sodahub-org/sodam/releases/download/v0.4.2/sodam-0.4.2-1-x86_64.pkg.tar.zst")
source_aarch64=("https://github.com/sodahub-org/sodam/releases/download/v0.4.2/sodam-0.4.2-1-aarch64.pkg.tar.zst")
sha256sums_x86_64=('444ecd18688dcf6e4043d91eece42fa0dc8be529b43ea683581670642a9a8d8d')
sha256sums_aarch64=('c44b04fcb1b447ffcefdd1503413203efb0ff6f831f1a9e01c11375d36a2cc19')

package() {
  bsdtar -xf "$srcdir/sodam-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "$pkgdir" usr
}
