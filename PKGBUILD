# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname='koushi-matrix-bin'
_pkgver='0.42.5'
pkgver='0.42.5'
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
source_x86_64=("Koushi_0.42.5_x86_64.tar.gz::https://github.com/shinaoka/koushi-matrix/releases/download/v${_pkgver}/Koushi-linux-x64-pacman.tar.gz")
sha512sums_x86_64=('52584325c2ce6270612941b49b621c9d69bc8994f846030a83aa9484dc012f03dc064e2a378e2630af18f8963a418fd988c6f89be8ef92ffe4bc409b1301557c')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
