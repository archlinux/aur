# Maintainer: Chris <goabonga@pm.me>

pkgname=player-gpd
pkgver=0.4.0
pkgrel=1
pkgdesc='Terminal audio and video player'
arch=('x86_64' 'aarch64')
url='https://github.com/goabonga/player-gpd'
license=('MIT')
depends=('ctui>=0.2.0' 'ncurses' 'json-c' 'ffmpeg' 'sdl2-compat' 'alsa-lib' 'chafa'
         'glib2' 'glibc' 'libgcc' 'libstdc++')
makedepends=('pkgconf' 'toml11')
checkdepends=('python')
# !lto: the upstream build uses -Werror, which LTO turns on false warnings.
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# First release: run updpkgsums once v$pkgver is published on GitHub.
sha256sums=('0f1184bf7fe0e125825c9754e6c8e75b866dbc8e059b3f7e431608f421cb8634')

build() {
  cd "$pkgname-$pkgver"
  make all
}

check() {
  cd "$pkgname-$pkgver"
  # The sanitizers are a development option of upstream.
  make SANITIZE= test
}

package() {
  cd "$pkgname-$pkgver"
  make install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
