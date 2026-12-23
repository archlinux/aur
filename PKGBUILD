# Maintainer: Niyoko Yuliawan (niyoko on the AUR)

pkgname=ytm-rs-nightly-bin
pkgver=0.5.1nightly.20261223
pkgrel=1
pkgdesc='Native YouTube Music client (nightly binary build)'
arch=('x86_64')
url='https://github.com/grapedjuice/ytm-rs'
license=('GPL-3.0-only' 'Apache-2.0')
# desktop-file-utils registers the Jam URL handler.
depends=('alsa-lib' 'cairo' 'dbus' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2'
         'glibc' 'gst-plugins-good' 'gtk3' 'libgcc'
         'libsoup3' 'libstdc++' 'libxkbcommon-x11' 'webkit2gtk-4.1')
optdepends=('libpulse: song recognition via parec')
# Match the epoch used by upstream's Arch package.
provides=("ytm-rs=1:$pkgver")
conflicts=('ytm-rs')
options=('!strip' '!debug')

_archive="ytm-rs-${pkgver/nightly/.nightly}-1-${arch[0]}.pkg.tar.zst"
source=("$url/releases/download/v${pkgver/nightly/-nightly}/$_archive")
noextract=("$_archive")
sha256sums=('b2f8ef96b670d22a83007749894b56b80608fdb3d95c480a9f4cdee3314f0a76')

package() {
  # Copy the payload without the upstream pacman metadata.
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/ytm-rs" "$pkgdir/usr/share/licenses/$pkgname"
}
