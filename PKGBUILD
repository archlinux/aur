# SPDX-License-Identifier: 0BSD
pkgname=sdat-bin
pkgver=2.10.0
pkgrel=1
pkgdesc='Unofficial native GTK4 / Adwaita music streaming client for TIDAL'
arch=('x86_64')
url='https://github.com/Nichokas/SDAT'
license=('GPL-3.0-or-later')
depends=('dconf' 'glib-networking' 'glib2' 'glibc' 'graphene' 'gst-plugins-bad'
         'gst-plugins-base' 'gst-plugins-base-libs' 'gst-plugins-good'
         'gstreamer' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libgcc'
         'libsecret')
optdepends=('gnome-keyring: Secret Service for storing TIDAL credentials'
            'gst-libav: additional audio codecs'
            'gst-plugin-pipewire: bit-perfect playback')
provides=("sdat-desktop=$pkgver")
conflicts=('sdat-desktop' 'tonearm')
options=('!strip' '!debug')
source=("$url/releases/download/desktop-v$pkgver/sdat-desktop-$pkgver-arch-x86_64.tar.zst")
sha256sums=('4ddd7bafe344a040d5c3450275e6f6e79c114fad819e2f1e88bd5c56336d1e88')

package() {
    cp -a -- "$srcdir/usr" "$pkgdir/"
}
