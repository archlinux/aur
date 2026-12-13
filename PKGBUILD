# Maintainer: hzxiaxz <hzxiaxz at gmail dot com>
pkgname='koushi-matrix-bin'
_pkgver='0.42.0'
pkgver='0.42.0'
pkgrel='2'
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
source_x86_64=("Koushi_0.42.0_x86_64.tar.gz::https://github.com/shinaoka/koushi-matrix/releases/download/v${_pkgver}/Koushi-linux-x64-pacman.tar.gz")
sha512sums_x86_64=('5283353e30de5ae8baa828b8ee4953205c5ffd85034519c1c51d00f800bc56d4e3d8f7c1ab12e8e62f6f081307ff13817f951377db3498de0351499b24b10ef3')

package() {
  cp -a "$srcdir/data/." "$pkgdir/"
}
