# Maintainer: Dmitry Yarikov <dmitry@yarikov.com>
pkgname=kvn-tui-bin
pkgver=0.39.1
pkgrel=1
pkgdesc="Terminal VPN client for Arch Linux with vim navigation (transitional, replaced by kvn-bin)"
arch=('x86_64')
url="https://github.com/yarikov/kvn"
license=('MIT')
install=kvn-tui.install
depends=('gcc-libs' 'dbus' 'libcap' 'sing-box>=1.14')
optdepends=(
    'xdg-utils: open the project support page from the TUI'
    'wl-clipboard: clipboard integration on Wayland'
    'xclip: clipboard integration on X11 (preferred)'
    'xsel: clipboard integration on X11 (alternative)'
)
provides=('kvn' 'kvn-tui')
conflicts=('kvn' 'kvn-tui')
options=('!debug' '!strip')
source_x86_64=("$url/releases/download/v$pkgver/kvn-tui-$pkgver-x86_64-linux.tar.gz")
sha256sums_x86_64=('2a3c9063c2e3a5acd46d2fa41950904299ae8b83efaa54c70bc8d3db3e2d9ff0')

package() {
    cd "kvn-$pkgver-$CARCH-linux"
    install -Dm755 kvn "$pkgdir/usr/bin/kvn"
    ln -s kvn "$pkgdir/usr/bin/kvn-tui"
    install -Dm644 kvn-tui.service "$pkgdir/usr/lib/systemd/user/kvn-tui.service"
    install -Dm644 kvn-tui-sing-box-capabilities.hook \
        "$pkgdir/usr/share/libalpm/hooks/kvn-tui-sing-box-capabilities.hook"
    install -Dm644 kvn.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/kvn.svg"
    local set
    for set in papercraft arcade; do
        install -Dm644 "$set.svg.tpl" "$pkgdir/usr/share/omarchy/icons/$set/kvn.svg.tpl"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
