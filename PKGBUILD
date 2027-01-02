# Maintainer: akirco

pkgname=biliterm-bin
_tag='v0.4.1'
pkgver=0.4.1
pkgrel=1
pkgdesc='Bilibili terminal UI built with Rust and OpenTUI'
arch=('x86_64')
url='https://github.com/akirco/biliterm'
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('biliterm')
conflicts=('biliterm')
optdepends=(
  'mpv: external player'
  'yt-dlp: resolve page URLs in mpv'
)
options=('!strip')
source=("biliterm-${_tag}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/akirco/biliterm/releases/download/${_tag}/biliterm-${_tag}-x86_64-unknown-linux-gnu.tar.gz")
# Legacy beta releases were hosted separately:
#source=("biliterm-${_tag}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/akirco/biliterm-beta-releases/releases/download/${_tag}/biliterm-${_tag}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('9972d5d06b41b71ef7f9f972ab12308947c6859325585624b1482ed1ae52a86f')

package() {
  install -Dm755 "$srcdir/biliterm" "$pkgdir/usr/bin/biliterm"
}
