# Maintainer: Niyoko Yuliawan (niyoko on the AUR)

pkgname=ytm-rs-bin
pkgver=0.5.0
pkgrel=1
# Upstream returned to its 0.x version series after v2.0.2.
epoch=1
pkgdesc='Aeri, a native YouTube Music client'
arch=('x86_64')
url='https://github.com/grapedjuice/ytm-rs'
license=('GPL-3.0-only' 'Apache-2.0')
# desktop-file-utils registers the Jam URL handler.
depends=('alsa-lib' 'cairo' 'dbus' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2'
         'glibc' 'gst-plugins-good' 'gtk3' 'libgcc'
         'libsoup3' 'libstdc++' 'libxkbcommon-x11' 'webkit2gtk-4.1')
optdepends=('libpulse: song recognition via parec')
provides=("ytm-rs=$epoch:$pkgver" "aeri-bin=$epoch:$pkgver")
conflicts=('ytm-rs')
options=('!strip' '!debug')

_archive="ytm-rs-$pkgver-1-${arch[0]}.pkg.tar.zst"
source=("$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
sha256sums=('d2b0f7ac4c3d938c49befa5f07beaedd56b37fdf6552abce725fa6e06438a69e')

package() {
  # Copy the payload without the upstream pacman metadata.
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/ytm-rs" "$pkgdir/usr/share/licenses/$pkgname"
}
