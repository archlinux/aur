# Maintainer: sodahub-org <https://github.com/sodahub-org/sodam>
pkgname=sodam-bin
pkgver=0.4.3
pkgrel=1
pkgdesc='Native Qishui Music desktop client built with GPUI (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/sodahub-org/sodam'
license=('AGPL-3.0-or-later')
depends=('alsa-lib' 'dbus' 'fontconfig' 'freetype2' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb')
provides=('sodam')
conflicts=('sodam')
options=('!strip' '!debug')
source_x86_64=("https://github.com/sodahub-org/sodam/releases/download/v0.4.3/sodam-0.4.3-1-x86_64.pkg.tar.zst")
source_aarch64=("https://github.com/sodahub-org/sodam/releases/download/v0.4.3/sodam-0.4.3-1-aarch64.pkg.tar.zst")
sha256sums_x86_64=('38b9f489c3439be90986ea344457a27afc09d42ddb3cffb02d49dc66b4224a41')
sha256sums_aarch64=('f233efdcdf730650b0527f93ad1a8d309fc18fe31f7196ebb7a6e87f48f2124b')

package() {
  bsdtar -xf "$srcdir/sodam-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "$pkgdir" usr
}
