# Maintainer: Guillaume Lefranc <guillaume@signal18.io>
pkgname=firezone-client-gui-bin
pkgver=1.5.23
pkgrel=1
pkgdesc="Firezone GUI client for Linux - WireGuard-based VPN client"
arch=('x86_64')
url="https://github.com/firezone/firezone"
license=('Apache')
depends=('gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator')
optdepends=('wireguard-tools: for WireGuard functionality')
provides=('firezone-client-gui-bin')
conflicts=('firezone-client-gui')
install=firezone-client-gui-bin.install
source=("https://github.com/firezone/firezone/releases/download/gui-client-${pkgver}/firezone-client-gui-linux_${pkgver}_x86_64.deb")

package() {
    # Unpack straight from the .deb into $pkgdir, so that archives left in
    # $srcdir by earlier builds can't end up in the package. The glob covers
    # upstream changing compression (.gz up to 1.5.21, .xz in 1.5.22).
    bsdtar -xOf "$srcdir/firezone-client-gui-linux_${pkgver}_x86_64.deb" 'data.tar.*' |
        bsdtar -xf - -C "$pkgdir"
    
    # Set proper permissions
    find "$pkgdir" -type f -exec chmod 644 {} \;
    find "$pkgdir" -type d -exec chmod 755 {} \;
    
    # Make binaries executable
    find "$pkgdir/usr/bin" -type f -exec chmod 755 {} \; 2>/dev/null || true
    
    # Ensure desktop file is properly installed
    if [ -f "$pkgdir/usr/share/applications/firezone-client-gui.desktop" ]; then
        desktop-file-validate "$pkgdir/usr/share/applications/firezone-client-gui.desktop" 2>/dev/null || true
    fi
}
sha256sums=('3e24e3ccd7af8d22b65d28c6d116b579ff5c122ec42cc77cba76cbe1cc88bbe7')
