# Maintainer: Valentin Batz <valentin.batz+archlinux@posteo.de>

pkgname=tca-calendar-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Desktop calendar for CalDAV with clocko:do time tracking"
arch=('x86_64')
url="https://github.com/hrzlgnm/tca"
license=('MIT' 'OFL-1.1' 'GPL-2.0-only OR GPL-3.0-only')
depends=('cairo' 'dbus' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'libayatana-appindicator' 'libsoup3' 'pango' 'webkit2gtk-4.1')
options=('!strip' '!emptydirs')
conflicts=('tca' 'tca-calendar')
source_x86_64=("https://github.com/hrzlgnm/tca/releases/download/v$pkgver/tca_${pkgver}_amd64.deb" "tca_${pkgver}_amd64.deb.sig::https://github.com/hrzlgnm/tca/releases/download/v$pkgver/tca_${pkgver}_amd64.deb.asc" "https://github.com/hrzlgnm/tca/releases/download/v$pkgver/tca_linux_x64" "tca_linux_x64.sig::https://github.com/hrzlgnm/tca/releases/download/v$pkgver/tca_linux_x64.asc")
sha256sums_x86_64=('c2b0226b402d55599ddf068880fdd250994fbc7d86780d77feb87212cdc385c4' 'SKIP' '335d85355394b2dfb25f4727f589478cde2bdb10460a92f274a9f7578a1fa269' 'SKIP')
validpgpkeys=('030E86C19549819CB9BA36B8A97DB931AA7EFF13')
package() {
    # The .deb contains the icons, .desktop file and other files installed to shared.
    tar -xz -f data.tar.gz -C "${pkgdir}"
    install -Dm644 "${pkgdir}/usr/share/doc/tca/LICENSE" "${pkgdir}/usr/share/licenses/tca-calendar-bin/LICENSE"
    install -Dm644 "${pkgdir}/usr/share/doc/tca/Geist-OFL.txt" "${pkgdir}/usr/share/licenses/tca-calendar-bin/Geist-OFL.txt"
    install -Dm644 "${pkgdir}/usr/share/doc/tca/dictionary-de_DE.txt" "${pkgdir}/usr/share/licenses/tca-calendar-bin/dictionary-de_DE.txt"
    install -Dm644 "${pkgdir}/usr/share/doc/tca/dictionary-en_US.txt" "${pkgdir}/usr/share/licenses/tca-calendar-bin/dictionary-en_US.txt"
    # The bundler marks the .deb's binary as installed from a .deb: take the
    # unbundled one instead.
    install -Dm755 tca_linux_x64 "${pkgdir}/usr/bin/tca"
}
