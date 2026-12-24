# Maintainer: Umar Alfarouk <medrivia@gmail.com>

# Repack of upstream's official Arch package. "_acnrev" is upstream's desktop
# build revision embedded in the asset name; upstream increments it on every
# desktop release — bump it together with pkgver.
_acnrev=122
pkgname=magnitude-desktop
pkgver=0.3.51
pkgrel=1
pkgdesc="Discover and run local models"
arch=('x86_64')
url="https://magnitude.dev"
license=('Apache-2.0')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc>=2.34'
         'gtk3' 'libarchive' 'libcups' 'libgcc' 'libnotify' 'libsecret' 'libx11'
         'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'polkit' 'systemd-libs'
         'util-linux' 'xdg-utils')
install=magnitude-desktop.install
source=("magnitude-desktop-$pkgver-${_acnrev}-x86_64.pkg.tar.zst::https://github.com/magnitudedev/magnitude/releases/download/%40magnitudedev%2Fcli%40$pkgver/magnitude-desktop-$pkgver-${_acnrev}-x86_64.pkg.tar.zst")
sha256sums=('a888860830175159e2ff90c0ec38ef757a03cd96ebdb40f7c6fd1a99e25ec1f3')
options=('!strip' '!debug')

package() {
  cd "$pkgdir"

  bsdtar -xf "$srcdir/magnitude-desktop-$pkgver-${_acnrev}-x86_64.pkg.tar.zst" \
    --exclude='.PKGINFO' --exclude='.MTREE' --exclude='.INSTALL'

  # bsdtar drops the setuid bit when extracting as a non-root user
  chmod 4755 usr/lib/magnitude-desktop/chrome-sandbox
}
