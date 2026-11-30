# Maintainer: sylvainb
pkgname=('kesl-gui')
pkgver=12.5.0.1569
_pkgverbuild=$(echo ${pkgver} | cut -d "." -f 4)
_pkgver=$(echo ${pkgver} | cut -d "." -f 1-3)
pkgrel=1
arch=('x86_64')
pkgdesc='Kaspersky Endpoint Security 12.5.0 for Linux (GUI)'
url='https://support.kaspersky.com/help/KES4Linux/12.5.0/en-US/264264.htm'
license=('custom')
noextract=("kesl-gui_${_pkgver}-${_pkgverbuild}_amd64.deb")
depends=('perl' 'kesl' 'freetype2')
options=("!strip")
install="${pkgname}.install"

#https://www.kaspersky.com/small-to-medium-business-security/downloads/endpoint?utm_content=downloads
#They always change that "2e87cd4574424b4b88dbcb010ee0f022" thing so there is no point of generating download link based on pkg version
source=( "https://products.s.kaspersky-labs.com/endpoints/keslinux10/12.5.0.1569/multilanguage-INT-12.5.0.1569/7f741f26a4be485a826b08c33e060373/kesl-gui_12.5.0-1569_amd64.deb"
         "${pkgname}.install")

sha256sums=('39c88125e2ba4ee350eca9aed44ffbf9eab344ac8b6337e500d5347eb734dd28'
            '6eb8fdafdd0811ed25d7b36541f8214e1c3b4f9989d8e1df448311535827121a')

validpgpkeys=('6AFE173577C4CBD621DF217FD093435AA3ED2C4A')

package_kesl-gui(){
    KESLIDIR=${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}

    bsdtar -xf kesl-gui_${_pkgver}-${_pkgverbuild}_amd64.deb
    bsdtar -xf data.tar.xz -C ${pkgdir}/

    [ ! -d "${pkgdir}/var/opt/kaspersky/kesl-gui/pkgscripts" ] && mkdir -p ${pkgdir}/var/opt/kaspersky/kesl-gui/pkgscripts
    bsdtar -xf control.tar.gz -C ${pkgdir}/var/opt/kaspersky/kesl-gui/pkgscripts

    chmod 711 ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/ \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/ \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/shared/loc/

    chmod 511 ${pkgdir}/var/opt/kaspersky/kesl/ \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver} \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/bin/ \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/lib64/ \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/libexec/ \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/shared/ \
        ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/shared/init/storage/

    chmod 500 ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/shared/init/

    #plasma 6 stores service menu in different location
    mkdir -p ${pkgdir}/usr/share/kio/servicemenus/
    mv ${pkgdir}/usr/share/kservices5/ServiceMenus/kaspersky-kesl.desktop ${pkgdir}/usr/share/kio/servicemenus/kaspersky-kesl.desktop
    rmdir ${pkgdir}/usr/share/kservices5/ServiceMenus
    rmdir ${pkgdir}/usr/share/kservices5
}


