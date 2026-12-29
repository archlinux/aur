# Maintainer: Niyoko Yuliawan (niyoko on the AUR)

pkgname=aeri-nightly-bin
pkgver=0.5.2nightly.20261228
pkgrel=1
pkgdesc='Aeri, a native YouTube Music client (nightly binary build)'
arch=('x86_64')
url='https://github.com/grapedjuice/aeri'
license=('GPL-3.0-only' 'Apache-2.0')
# desktop-file-utils registers the Jam URL handler.
depends=('alsa-lib' 'cairo' 'dbus' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2'
         'glibc' 'gst-plugins-good' 'gtk3' 'libgcc'
         'libsoup3' 'libstdc++' 'libxkbcommon-x11' 'webkit2gtk-4.1')
optdepends=('libpulse: song recognition via parec')
# Match the epoch used by upstream's Arch package.
provides=("ytm-rs=1:$pkgver" "aeri=1:$pkgver" "ytm-rs-nightly-bin=$pkgver")
conflicts=('aeri' 'ytm-rs' 'ytm-rs-nightly-bin')
replaces=('ytm-rs-nightly-bin')
options=('!strip' '!debug')

_archive="aeri-${pkgver/nightly/.nightly}-1-${arch[0]}.pkg.tar.zst"
source=("$url/releases/download/v${pkgver/nightly/-nightly}/$_archive")
noextract=("$_archive")
sha256sums=('0eb54ea646672429bcc2b61754be44bc0099c6e0c4fcc6e35560b49b4b0e9758')

package() {
  # Copy the payload without the upstream pacman metadata.
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/ytm-rs" "$pkgdir/usr/share/licenses/$pkgname"
}
