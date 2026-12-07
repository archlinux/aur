# Maintainer: guitaripod <marcus@midgarcorp.cc>
pkgname=crucible-server-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Companion to Plex for Crucible: skips, Previously On and answers from a model you choose"
arch=('x86_64' 'aarch64')
url="https://github.com/guitaripod/Crucible/tree/master/server"
license=('GPL-3.0-only')
depends=('ffmpeg')
provides=('crucible-server')
conflicts=('crucible-server')
source_x86_64=("crucible-server-0.12.0-linux-x86_64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.12.0/crucible-server-0.12.0-linux-x86_64.tar.gz")
source_aarch64=("crucible-server-0.12.0-linux-aarch64.tar.gz::https://github.com/guitaripod/Crucible/releases/download/server-v0.12.0/crucible-server-0.12.0-linux-aarch64.tar.gz")
sha256sums_x86_64=('be0c831ca4a400d06222981ca3c6cea2b5cdee0becaf187cd12ded0c0c2fc71f')
sha256sums_aarch64=('00cccd991f40698cbd4c74b4788c8369e074deb74f7df4108381bbe0b951d2bc')

package() {
    install -Dm755 crucible-server "$pkgdir/usr/bin/crucible-server"
    install -Dm644 README.md "$pkgdir/usr/share/doc/crucible-server/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
