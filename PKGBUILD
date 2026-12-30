pkgname=nexus-player-bin
pkgver=1.0.1
pkgrel=1
_appver=1.0.1
pkgdesc='Native Emby and Jellyfin desktop player with libmpv'
arch=('x86_64')
url='https://github.com/MareDevi/nexus'
license=('MIT')
depends=('gtk4>=4.16' 'mpv')
optdepends=('libsecret: system credential storage')
provides=('nexus-player')
conflicts=('nexus-player' 'nexus-bin')
options=('!strip')
source=("$url/releases/download/v${_appver}/Nexus-${_appver}-linux-x86_64.tar.gz")
sha256sums=('1a20e8c0f02d2ee31d51168ef520d2736ddb5f91bb4d799f9cf4bbfa8c5e5d3b')

package() {
    cd "$srcdir/Nexus"
    install -dm755 "$pkgdir/opt/nexus" "$pkgdir/usr/bin"
    cp -a Nexus nsh "$pkgdir/opt/nexus/"
    chmod 755 "$pkgdir/opt/nexus/Nexus"
    ln -s /opt/nexus/Nexus "$pkgdir/usr/bin/nexus"
    ln -s /opt/nexus/Nexus "$pkgdir/usr/bin/Nexus"
    local id=moe.maredevi.nexus
    install -Dm644 "$id.desktop" -t "$pkgdir/usr/share/applications"
    install -Dm644 "$id.metainfo.xml" -t "$pkgdir/usr/share/metainfo"
    install -Dm644 "$id.png" -t "$pkgdir/usr/share/icons/hicolor/512x512/apps"
    install -Dm644 "$id.png" -t "$pkgdir/usr/share/pixmaps"
    install -Dm644 LICENSE THIRD_PARTY_LICENSES.md -t "$pkgdir/usr/share/licenses/$pkgname"
}
