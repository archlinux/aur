# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname='koushi-matrix-bin'
_pkgver='0.42.1'
pkgver='0.42.1'
pkgrel='1'
pkgdesc='Koushi — a Matrix desktop client.'
arch=('x86_64')
url='https://github.com/matrix-org/matrix-rust-sdk'
license=('MIT OR Apache-2.0')
depends=('dbus' 'libsecret' 'openssl' 'cairo' 'gdk-pixbuf2' 'glib2' 'hicolor-icon-theme' 'org.freedesktop.secrets' 'hunspell' 'hunspell-dictionary' 'xdg-utils' 'libayatana-appindicator' 'webkit2gtk-4.1' 'gtk3')
optdepends=('gst-plugins-good: audio and video playback' 'gst-libav: H.264 and AAC playback')
provides=('koushi-desktop' 'koushi-matrix')
conflicts=('koushi-desktop' 'koushi-matrix')
replaces=()
# the binaries are already built, makepkg must not strip them or split their debug symbols
options=('!strip' '!debug')
source_x86_64=("Koushi_0.42.1_x86_64.tar.gz::https://github.com/shinaoka/koushi-matrix/releases/download/v${_pkgver}/Koushi-linux-x64-pacman.tar.gz")
sha512sums_x86_64=('680a94f05bb73e8bb233b269ec9cd730d34ca67f8f0eacc9fb9d4d0efa74ad3cca62a150e7f095b8573f5ae64e917bba1b4712402ca86ac1fb36565e7801008c')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
