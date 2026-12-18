# Maintainer: LargeModGames
pkgname=rs-pug-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="Blazing fast tui music player"
arch=('x86_64')
url="https://github.com/JustRoccat/rs-pug"
license=('GPL-2.0-only')
depends=('gcc-libs' 'glibc' 'mpv' 'yt-dlp')
optdepends=('libpulse: visualizer capture through parec'
            'pipewire: visualizer capture through pw-cat')
provides=('rs-pug')
conflicts=('rs-pug')
source_x86_64=("$url/releases/download/v$pkgver/rs-pug-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('c963dc3a1db2632ec1591a4220f377ca64f234759ccc05c6efa24361de859565')

package() {
  cd "rs-pug-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 rs-pug "$pkgdir/usr/bin/rs-pug"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
