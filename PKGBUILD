# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname='koushi-matrix-bin'
_pkgver='0.42.3'
pkgver='0.42.3'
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
source_x86_64=("Koushi_0.42.3_x86_64.tar.gz::https://github.com/shinaoka/koushi-matrix/releases/download/v${_pkgver}/Koushi-linux-x64-pacman.tar.gz")
sha512sums_x86_64=('427961b449ca74db33fa4562f8f20d8c12d17940bc339256f4af75a95250c10da4b3ef091536b93f0bff08f4c2d088e9c2147500596fafaf736fbdb698608db1')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
