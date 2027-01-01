# Maintainer: Niyoko Yuliawan (niyoko on the AUR)

pkgname=aeri-nightly-bin
pkgver=0.5.3nightly.20270101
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
sha256sums=('0cf30dae267f3da0099da075c4451f0ed3340a458bc642949dbc510901bbee4a')

package() {
  # Copy the payload without the upstream pacman metadata.
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/ytm-rs" "$pkgdir/usr/share/licenses/$pkgname"
}
