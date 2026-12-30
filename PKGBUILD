# Maintainer: guitaripod <marcus@midgarcorp.cc>
pkgname=crucible-server-bin
pkgver=0.19.0
pkgrel=1
pkgdesc="Companion to Plex for Crucible: search in your own words, recaps and subtitles from a model you choose"
arch=('x86_64' 'aarch64')
url="https://github.com/guitaripod/Crucible/tree/master/server"
license=('GPL-3.0-only')
depends=('ffmpeg')
provides=('crucible-server')
conflicts=('crucible-server')
source_x86_64=("crucible-server-0.19.0-linux-x86_64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.19.0/crucible-server-0.19.0-linux-x86_64.tar.gz")
source_aarch64=("crucible-server-0.19.0-linux-aarch64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.19.0/crucible-server-0.19.0-linux-aarch64.tar.gz")
sha256sums_x86_64=('6f9e89a13ff2aaae08c39a047f69e366d7fdccaf86ad57040acb1b477c1500b6')
sha256sums_aarch64=('f6fda0c99d4f7da8eec6403e39e77a625d3a8ff2aa27a77ec77b65f36196181c')

package() {
    install -Dm755 crucible-server "$pkgdir/usr/bin/crucible-server"
    install -Dm644 README.md "$pkgdir/usr/share/doc/crucible-server/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
