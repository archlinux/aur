# Maintainer: azerty-xmpp
# Owner: ycftbwc

pkgname=flowingside-bin
pkgver=2.1.1
pkgrel=1
pkgdesc="Fast, zero-hassle CLI download manager for links, torrents, Soulseek, SFTP, and video streams (prebuilt binary)"
arch=('x86_64')
url="https://github.com/ycftbwc/flowingside"
license=('MIT')
depends=('libtorrent-rasterbar' 'curl' 'libssh2' 'sqlite' 'liburing' 'pugixml' 'openssl' 'libcrypto.so=4-64' 'zlib' 'zstd')
optdepends=('ffmpeg: download and remux HLS/DASH video streams'
            'yt-dlp: download from 1,000+ media sites (YouTube, Twitch, Vimeo, etc.)')
provides=('flowingside')
conflicts=('flowingside')
source=("$pkgname-$pkgver::$url/releases/download/v$pkgver/flowingside-linux-x86_64-arch"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/ycftbwc/flowingside/v$pkgver/LICENSE")
sha256sums=('8a811be5b166fecce5cc9eb9084a68276fcc472aacda5de164f5ea2f11c60ef7'
            '05164e26006d0bcade2bf2f77e15e03208e43e50a50c935157bb8f7faf0bf338')
options=('!strip')

package() {
  install -Dm755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/flowingside"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
