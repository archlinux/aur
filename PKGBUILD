# Maintainer: Aldo Latino <aldolat at gmail dot com>

pkgname=rastinvoice-bin
_pkgname=rastinvoice
pkgver=1.4.0
pkgrel=1
pkgdesc="Viewer for Italian electronic invoices (FatturaPA) in XML and P7M format"
arch=('x86_64')
url="https://www.rastinvoice.it"
_repo="digitarenet/rastinvoice-fattura-elettronica"
license=('EUPL-1.2' 'OFL-1.1')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
         'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# Upstream's binary is already stripped.
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-amd64.deb::https://github.com/${_repo}/releases/download/v${pkgver}/RastInvoice-linux-amd64.deb"
        "${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/${_repo}/v${pkgver}/LICENSE"
        "${_pkgname}-${pkgver}-OFL.txt::https://raw.githubusercontent.com/${_repo}/v${pkgver}/crates/rustinvoice-render/font/OFL-TitilliumWeb.txt")
sha256sums=('c3099b80b0c07bc5f361a01da9728c37f0868e7e63735634b39db81df3a478fe'
            '57fb42fbcd0b037ce528ed8f72f1ec095d67bc6825ecf1448ff39be1fe68a4b4'
            '72a06c86e19bea241f4d6cdafe616518830f8625a5c25b5a9b125d03cf309313')

package() {
    # makepkg has already unpacked the .deb; the program is in data.tar.gz.
    bsdtar -xf data.tar.gz --no-same-owner -C "${pkgdir}"

    # EUPL-1.2 is not in the common licenses package; the OFL covers the
    # Titillium Web font embedded in the program.
    install -Dm644 "${_pkgname}-${pkgver}-LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${_pkgname}-${pkgver}-OFL.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/OFL-TitilliumWeb.txt"
}
