# Maintainer: KR. LABORATORIES <info at kr-labs dot com dot ua>
pkgname=wgdeck
pkgver=0.5.0
pkgrel=1
pkgdesc='Lightweight WireGuard client with kill switch and tray, built on wg-quick (no NetworkManager)'
arch=('any')
url='https://github.com/krlabs/wgdeck'
license=('MIT')
depends=('python' 'python-gobject' 'gtk3' 'glib2' 'pango' 'hicolor-icon-theme' 'wireguard-tools' 'iproute2' 'nftables' 'polkit' 'systemd')
makedepends=('git' 'make')
optdepends=('libayatana-appindicator: tray icon on KDE Plasma and GNOME'
            'openresolv: apply DNS servers from VPN configs'
            'systemd-resolvconf: apply DNS servers from VPN configs with systemd-resolved')
install=wgdeck.install
source=("git+$url.git#tag=v$pkgver?signed")
sha256sums=('SKIP')
validpgpkeys=('FA7B7EC50167FD387F34B88D45980CC4152FD9A5') # Vitaly Krasheninin <vitaly@krasheninin.tech>

check() {
    cd "$pkgname"
    make check
}

package() {
    cd "$pkgname"
    make DESTDIR="$pkgdir" install
}
