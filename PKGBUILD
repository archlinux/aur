# Maintainer: syl <arch@mail.roidagaubert.net>
# Repack of the official Debian package published at
# https://proton.me/download/lumo/linux/<version>/Lumo_<version>_amd64.deb
pkgname=lumo-bin
pkgver=0.5.11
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
sha512sums=('ff938727a18e267f7a772683a0b453dc150feced7c168b596654a68af5a9f35224f391e3af24726fbe707875f4a88d0b2418b852356c4718357bc530040132ae')

package() {
    bsdtar -Oxf "Lumo_${pkgver}_amd64.deb" data.tar.gz | bsdtar -xf - -C "${pkgdir}"
}
