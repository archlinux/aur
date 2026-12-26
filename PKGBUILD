# Maintainer: GeiserX <9169332+GeiserX@users.noreply.github.com>
# Written by the akou release. A change made here is lost at the next one: propose it for
# https://github.com/GeiserX/akou/blob/main/scripts/bump-aur.ts

pkgname=akou-bin
pkgver=1.10.0
pkgrel=1
pkgdesc='Record calls on this computer, read them live and ask about them'
arch=('x86_64')
url='https://geiserx.github.io/akou/'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'libstdc++'
  'webkit2gtk-4.1'
)
optdepends=(
  'pipewire-pulse: sound server to record calls from'
  'pulseaudio: sound server to record calls from, instead of pipewire-pulse'
  'xorg-xwayland: show the window on Wayland'
  'xdg-utils: open links in the browser'
  'ffmpeg: transcribe audio files other than WAV'
)
provides=("akou=$pkgver")
conflicts=('akou')
# Stripping would cut off the program appended to the akou command and to Bun.
options=('!strip' '!debug')
source=("https://github.com/GeiserX/akou/releases/download/v$pkgver/akou-$pkgver-linux-x64.deb")
sha256sums=('8f1a785f226807ca5854f4ee468501b135f1085568b597c13088d7db641ce1c1')

package() {
  bsdtar -xf data.tar.zst -C "$pkgdir"
  # Arch keeps the credits under licenses, and has the GPL's text already.
  install -Dm644 "$pkgdir/usr/share/doc/akou/NOTICE" -t "$pkgdir/usr/share/licenses/$pkgname/"
  rm -r "$pkgdir/usr/share/doc"
}
