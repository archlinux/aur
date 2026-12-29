# Maintainer: Valentin Batz <valentin.batz+archlinux@posteo.de>
pkgname=mdns-browser-bin
pkgver=2.11.5
pkgrel=1
pkgdesc="A cross platform mDNS browsing app written in Rust using tauri and svelte "
arch=('x86_64')
url="https://github.com/hrzlgnm/mdns-browser"
license=('MIT' 'OFL-1.1')
depends=('cairo' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'libsoup3' 'pango' 'webkit2gtk-4.1')
options=('!strip' '!emptydirs')
conflicts=('mdns-browser')
source_x86_64=("https://github.com/hrzlgnm/mdns-browser/releases/download/v2.11.5/mdns-browser_${pkgver}_amd64.deb" "https://github.com/hrzlgnm/mdns-browser/releases/download/v2.11.5/mdns-browser_${pkgver}_amd64.deb.asc" "https://github.com/hrzlgnm/mdns-browser/releases/download/v2.11.5/mdns-browser_linux_x64" "https://github.com/hrzlgnm/mdns-browser/releases/download/v2.11.5/mdns-browser_linux_x64.asc")
sha256sums_x86_64=('809a43451b1cd6ffb4c2db84aa4ccb3cf0e4b720ae075d4904055287fc070836' 'SKIP' 'cf6a8fec4fed2425d3f5153dfc01fafb3267dd2a74d2677ee9ef896387bfc996' 'SKIP')
validpgpkeys=('030E86C19549819CB9BA36B8A97DB931AA7EFF13')
package() {
    # The .deb contains the icons, .desktop file and other files installed to shared.
    tar -xz -f data.tar.gz -C "${pkgdir}"
    # The .deb contains a binary that has auto updates enabled for the .deb.
    # We install a unbundled version of the binary to have auto updates disabled.
    install -Dm755 mdns-browser_linux_x64 "${pkgdir}/usr/bin/mdns-browser"
}
