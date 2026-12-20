# Maintainer: azerty-xmpp
# Owner: ycftbwc

pkgname=flowingside
pkgver=2.0.0
pkgrel=1
pkgdesc="Fast, zero-hassle CLI download manager for links, torrents, Soulseek, SFTP, and video streams"
arch=('x86_64' 'aarch64')
url="https://github.com/ycftbwc/flowingside"
license=('MIT')
depends=('libtorrent-rasterbar' 'curl' 'libssh2' 'sqlite' 'liburing' 'pugixml' 'openssl' 'zlib' 'zstd')
makedepends=('gcc' 'pkgconf' 'boost' 'python')
optdepends=('ffmpeg: download and remux HLS/DASH video streams'
            'yt-dlp: download from 1,000+ media sites (YouTube, Twitch, Vimeo, etc.)')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d5bbf4b4e511a1f278848b01dbb7301e4a254d91fab46aa47fa28462d07599f4')

build() {
  cd "$pkgname-$pkgver"
  python3 build.py --release -j2
}

check() {
  cd "$pkgname-$pkgver"
  python3 build.py --release --test -j2
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 build/flowingside "$pkgdir/usr/bin/flowingside"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
