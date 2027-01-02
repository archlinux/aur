# Maintainer: guitaripod <marcus@midgarcorp.cc>
pkgname=crucible-server-bin
pkgver=0.20.0
pkgrel=1
pkgdesc="Companion to Plex for Crucible: search in your own words, recaps and subtitles from a model you choose"
arch=('x86_64' 'aarch64')
url="https://github.com/guitaripod/Crucible/tree/master/server"
license=('GPL-3.0-only')
depends=('ffmpeg')
provides=('crucible-server')
conflicts=('crucible-server')
source_x86_64=("crucible-server-0.20.0-linux-x86_64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.20.0/crucible-server-0.20.0-linux-x86_64.tar.gz")
source_aarch64=("crucible-server-0.20.0-linux-aarch64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.20.0/crucible-server-0.20.0-linux-aarch64.tar.gz")
sha256sums_x86_64=('eea6e9ebc0b5e48b65806b6f1c97249a9830acef5d31433b1f3792eea21cbe25')
sha256sums_aarch64=('f2651d67bde19a2495bbd76ee4223d34616c2e342e8e5de7f77a5c99ecbb213a')

package() {
    install -Dm755 crucible-server "$pkgdir/usr/bin/crucible-server"
    install -Dm644 README.md "$pkgdir/usr/share/doc/crucible-server/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
