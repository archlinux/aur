# Maintainer: Valentin Batz <valentin.batz+archlinux@posteo.de>

pkgname=zux-bin
pkgver=1.25.3
pkgrel=1
pkgdesc="mDNS-SD Visualizer - A cross platform mDNS browsing visualizer written in Rust using tauri and svelte"
arch=('x86_64')
url="https://github.com/hrzlgnm/zux"
license=('MIT' 'OFL-1.1')
depends=('cairo' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'libsoup3' 'pango' 'webkit2gtk-4.1')
options=('!strip' '!emptydirs')
conflicts=('zux')
source_x86_64=("https://github.com/hrzlgnm/zux/releases/download/v$pkgver/zux_${pkgver}_amd64.deb" "zux_${pkgver}_amd64.deb.sig::https://github.com/hrzlgnm/zux/releases/download/v$pkgver/zux_${pkgver}_amd64.deb.asc" "https://github.com/hrzlgnm/zux/releases/download/v$pkgver/zux_linux_x64" "zux_linux_x64.sig::https://github.com/hrzlgnm/zux/releases/download/v$pkgver/zux_linux_x64.asc")
sha256sums_x86_64=('032e8f651f10290703b4ad70c67b0af3a30d455ad0ccd38ed764ff48c9819427' 'SKIP' '246898328e3c9e83f4e76835695dbd21efce37743c65323b1d68f5949e526447' 'SKIP')
validpgpkeys=('030E86C19549819CB9BA36B8A97DB931AA7EFF13')
package() {
    # The .deb contains the icons, .desktop file and other files installed to shared.
    tar -xz -f data.tar.gz -C "${pkgdir}"
    # The .deb contains a binary that has auto updates enabled for the .deb.
    # We install a unbundled version of the binary to have auto updates disabled.
    install -Dm755 zux_linux_x64 "${pkgdir}/usr/bin/zux"
}
