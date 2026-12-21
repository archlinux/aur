# Maintainer: Dmitry Yarikov <dmitry@yarikov.com>
pkgname=kvn-bin
pkgver=0.40.0
pkgrel=1
pkgdesc="Terminal VPN client for Arch Linux with vim navigation"
arch=('x86_64' 'aarch64')
url="https://github.com/yarikov/kvn"
license=('MIT' 'GPL-3.0-or-later')
install=kvn.install
depends=('gcc-libs' 'dbus' 'libcap')
optdepends=(
    'xdg-utils: open the project support page from the TUI'
    'wl-clipboard: clipboard integration on Wayland'
    'xclip: clipboard integration on X11 (preferred)'
    'xsel: clipboard integration on X11 (alternative)'
)
provides=('kvn' 'kvn-tui')
conflicts=('kvn' 'kvn-tui')
options=('!debug' '!strip')
source_x86_64=("$url/releases/download/v$pkgver/kvn-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/kvn-$pkgver-aarch64-linux.tar.gz")
sha256sums_x86_64=('63b16fbb39873e2695aba36db9c82d06f6fff79a62531444da49c8b71d21672c')
sha256sums_aarch64=('1408dd6960052b67636d3acc97208a5542c106daa141c7927b7455c580089378')

package() {
    cd "kvn-$pkgver-$CARCH-linux"
    install -Dm755 kvn "$pkgdir/usr/bin/kvn"
    ln -s kvn "$pkgdir/usr/bin/kvn-tui"
    install -Dm644 kvn.service "$pkgdir/usr/lib/systemd/user/kvn.service"
    ln -s kvn.service "$pkgdir/usr/lib/systemd/user/kvn-tui.service"
    install -dm755 "$pkgdir/usr/lib/kvn"
    cp -R cores "$pkgdir/usr/lib/kvn/"
    install -Dm644 sing-box.LICENSE "$pkgdir/usr/share/licenses/$pkgname/sing-box"
    install -Dm644 sing-box.SOURCE "$pkgdir/usr/share/licenses/$pkgname/sing-box-source"
    install -Dm644 kvn.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/kvn.svg"
    local set
    for set in papercraft arcade; do
        install -Dm644 "$set.svg.tpl" "$pkgdir/usr/share/omarchy/icons/$set/kvn.svg.tpl"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
