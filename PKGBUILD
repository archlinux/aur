# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname='koushi-matrix-bin'
_pkgver='0.42.6'
pkgver='0.42.6'
pkgrel='1'
pkgdesc='Koushi — a Matrix desktop client.'
arch=('x86_64')
url='https://github.com/matrix-org/matrix-rust-sdk'
license=('MIT OR Apache-2.0')
depends=('dbus' 'libsecret' 'openssl' 'cairo' 'gdk-pixbuf2' 'glib2' 'hicolor-icon-theme' 'org.freedesktop.secrets' 'hunspell' 'hunspell-dictionary' 'xdg-utils' 'libayatana-appindicator' 'webkit2gtk-4.1' 'gtk3' 'libgcc')
optdepends=('gst-plugins-good: audio and video playback' 'gst-libav: H.264 and AAC playback')
provides=('koushi-desktop' 'koushi-matrix')
conflicts=('koushi-desktop' 'koushi-matrix')
replaces=()
# the binaries are already built, makepkg must not strip them or split their debug symbols
options=('!strip' '!debug')
source_x86_64=("Koushi_0.42.6_x86_64.tar.gz::https://github.com/shinaoka/koushi-matrix/releases/download/v${_pkgver}/Koushi-linux-x64-pacman.tar.gz")
sha512sums_x86_64=('bbf1d297cb955ab4ccbc5cba31e08d8af025a88764e366d10df6d073674ff374f5436a65a600ce3e5755b344296357736ce18c14faae2ba6a478ba622353ea34')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
