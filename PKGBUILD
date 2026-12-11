# Maintainer: syl <arch@mail.roidagaubert.net>
# Repack of the official Debian package published at
# https://proton.me/download/lumo/linux/<version>/Lumo_<version>_amd64.deb
pkgname=lumo-bin
pkgver=0.5.12
pkgrel=1
pkgdesc="Official desktop client for Lumo, Proton's privacy-first AI assistant"
arch=('x86_64')
url="https://lumo.proton.me"
license=('GPL-3.0-only')
options=('!debug')
depends=('gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator' 'dbus' 'libsoup3' 'hicolor-icon-theme')
optdepends=('gnome-keyring: secure credential storage'
            'kwallet: secure credential storage (KDE)')
provides=('lumo')
conflicts=('lumo')
source=("Lumo_${pkgver}_amd64.deb::https://proton.me/download/lumo/linux/${pkgver}/Lumo_${pkgver}_amd64.deb")
sha512sums=('fb72e0c3f30e81e631b021b63db80057a50c0920b78740fd0710ccdd79db3c79461831fef559691b9748a7af212ec584a9f6bb6b59c9a30c9bf3051a62123639')

package() {
    bsdtar -Oxf "Lumo_${pkgver}_amd64.deb" data.tar.gz | bsdtar -xf - -C "${pkgdir}"
}
