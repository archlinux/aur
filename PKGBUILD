# Maintainer: azerty-xmpp
# Owner: ycftbwc

pkgname=flowingside-bin
pkgver=1.1.1
pkgrel=1
pkgdesc="Fast, zero-hassle CLI download manager for links, torrents, SFTP, and video streams (prebuilt binary)"
arch=('x86_64')
url="https://github.com/ycftbwc/flowingside"
license=('MIT')
depends=('libtorrent-rasterbar' 'curl' 'libssh2' 'sqlite' 'liburing' 'pugixml' 'openssl' 'zlib' 'zstd')
optdepends=('ffmpeg: download and remux HLS/DASH video streams'
            'yt-dlp: download from 1,000+ media sites (YouTube, Twitch, Vimeo, etc.)')
provides=('flowingside')
conflicts=('flowingside')
source=("$pkgname-$pkgver::$url/releases/download/v$pkgver/flowingside-linux-x86_64-arch"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/ycftbwc/flowingside/v$pkgver/LICENSE")
sha256sums=('c704b7c479fe8571a543336df30d3c17eed19451b7168d3d9ab186e838a4fa52'
            '05164e26006d0bcade2bf2f77e15e03208e43e50a50c935157bb8f7faf0bf338')
options=('!strip')

package() {
  install -Dm755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/flowingside"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
