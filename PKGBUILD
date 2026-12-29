# Maintainer: Niyoko Yuliawan (niyoko on the AUR)

pkgname=aeri-bin
pkgver=0.5.1
pkgrel=1
# Upstream returned to its 0.x version series after v2.0.2.
epoch=1
pkgdesc='Aeri, a native YouTube Music client'
arch=('x86_64')
url='https://github.com/grapedjuice/aeri'
license=('GPL-3.0-only' 'Apache-2.0')
# desktop-file-utils registers the Jam URL handler.
depends=('alsa-lib' 'cairo' 'dbus' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2'
         'glibc' 'gst-plugins-good' 'gtk3' 'libgcc'
         'libsoup3' 'libstdc++' 'libxkbcommon-x11' 'webkit2gtk-4.1')
optdepends=('libpulse: song recognition via parec')
provides=("ytm-rs=$epoch:$pkgver" "aeri=$epoch:$pkgver" "ytm-rs-bin=$epoch:$pkgver")
conflicts=('aeri' 'ytm-rs' 'ytm-rs-bin')
replaces=('ytm-rs-bin')
options=('!strip' '!debug')

_archive="aeri-$pkgver-1-${arch[0]}.pkg.tar.zst"
source=("$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
sha256sums=('dae561c2beaad4db333fed7fd6ac9f0831bdac9608c9e8d75ae2e0392a7b8070')

package() {
  # Copy the payload without the upstream pacman metadata.
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/ytm-rs" "$pkgdir/usr/share/licenses/$pkgname"
}
