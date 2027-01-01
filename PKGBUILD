# Maintainer: rimehrab <contact@rimehrab.is-a.dev>

pkgname=lastwave-bin
_pkgname=lastwave
pkgver=3.3.1
pkgrel=1
pkgdesc='Desktop YouTube Music client with lossless addons, synced lyrics and scrobbling'
arch=('x86_64')
url='https://github.com/Clash-Projects/LastWave-Desktop'
license=('GPL-3.0-only')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gstreamer'
  'gtk3'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'mpv'
  'webkit2gtk-4.1'
)
optdepends=(
  'libpulse: system volume control via pactl'
  'xdg-utils: open links in the browser'
)
provides=("$_pkgname")
conflicts=("$_pkgname" 'lastwave-desktop')
options=('!strip' '!debug')
_deb="$_pkgname-$pkgver-$CARCH.deb"
source=("$_deb::$url/releases/download/v$pkgver/LastWave_${pkgver}_amd64.deb")
noextract=("$_deb")
sha256sums=('3bd06756d3dec312c66b6dc0743ae741ad3b1ed4e231fdd118218230239d04ed')

package() {
  bsdtar -xOf "$_deb" data.tar.gz | bsdtar -xf - -C "$pkgdir"
}
