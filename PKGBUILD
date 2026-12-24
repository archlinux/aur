# Maintainer: guitaripod <marcus@midgarcorp.cc>
pkgname=crucible-server-bin
pkgver=0.16.0
pkgrel=1
pkgdesc="Companion to Plex for Crucible: skips, Previously On and answers from a model you choose"
arch=('x86_64' 'aarch64')
url="https://github.com/guitaripod/Crucible/tree/master/server"
license=('GPL-3.0-only')
depends=('ffmpeg')
provides=('crucible-server')
conflicts=('crucible-server')
source_x86_64=("crucible-server-0.16.0-linux-x86_64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.16.0/crucible-server-0.16.0-linux-x86_64.tar.gz")
source_aarch64=("crucible-server-0.16.0-linux-aarch64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.16.0/crucible-server-0.16.0-linux-aarch64.tar.gz")
sha256sums_x86_64=('db09a2e546cf21e3b07c0c7c0097954881bf14d0b8cdf6776c7f90ebf05bfa0f')
sha256sums_aarch64=('1273968655473738ab0e2c3ae18b2b1e92ed720458f3eae54ecc7a5855fadf21')

package() {
    install -Dm755 crucible-server "$pkgdir/usr/bin/crucible-server"
    install -Dm644 README.md "$pkgdir/usr/share/doc/crucible-server/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
