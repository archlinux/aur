# Maintainer: sodahub-org <https://github.com/sodahub-org/sodam>
pkgname=sodam-bin
pkgver=0.4.4
pkgrel=1
pkgdesc='Native Qishui Music desktop client built with GPUI (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/sodahub-org/sodam'
license=('AGPL-3.0-or-later')
depends=('alsa-lib' 'dbus' 'fontconfig' 'freetype2' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb')
provides=('sodam')
conflicts=('sodam')
options=('!strip' '!debug')
source_x86_64=("https://github.com/sodahub-org/sodam/releases/download/v0.4.4/sodam-0.4.4-1-x86_64.pkg.tar.zst")
source_aarch64=("https://github.com/sodahub-org/sodam/releases/download/v0.4.4/sodam-0.4.4-1-aarch64.pkg.tar.zst")
sha256sums_x86_64=('77e80034156b07467e8ff2ce155cbddf58df50fcb85686f63311f51ad36beb55')
sha256sums_aarch64=('e2f9f3733f4a827d76555a9e2d1553c9e3d9b9b1eb1b972d686d2102a5cfbc24')

package() {
  bsdtar -xf "$srcdir/sodam-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "$pkgdir" usr
}
