# Maintainer: Vasilly Prokopyev <Vasilly.Prokopyev at google mail>
# Contributor: 欠陥電気 <misaka13514 at google mail>

pkgname=easyeda-bin
_pkgname=${pkgname%-bin}
pkgver=6.5.61
pkgrel=1
pkgdesc="A Simple and Powerful Electronic Circuit Design Tool"
arch=('x86_64')
url="https://easyeda.com/"
license=('LicenseRef-EasyEDA-Proprietary')
depends=('gtk3' 'nss' 'libxss' 'alsa-lib')
makedepends=('curl')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=(!debug)
source=("${_pkgname}-${pkgver}.zip::https://image.easyeda.com/files/${_pkgname}-linux-x64-${pkgver}.zip")
sha256sums=('28136f62b0dac9b4051ca0e467d69ab2c58b18360b4656d21ff9bfc15ccb6777')

prepare() {
    # https://gitlab.archlinux.org/pacman/pacman-contrib/-/issues/119
    curl -sSfL -o "LICENSE-$pkgver.html" "https://easyeda.com/page/legal"
}

package() {
    install -dm755 ${pkgdir}/opt/${_pkgname}
    mv ${srcdir}/easyeda-linux-x64/* ${pkgdir}/opt/${_pkgname}

    # icon
    local _icon
    for _icon in 16 32 128 256 512; do
        install -Dm644 ${pkgdir}/opt/${_pkgname}/icon/icon_${_icon}x${_icon}.png \
                       ${pkgdir}/usr/share/icons/hicolor/${_icon}x${_icon}/apps/${_pkgname}.png
        install -Dm644 ${pkgdir}/opt/${_pkgname}/icon/icon_${_icon}x${_icon}@2x.png \
                       ${pkgdir}/usr/share/icons/hicolor/${_icon}x${_icon}/apps/${_pkgname}.png
    done
    rm -rf ${pkgdir}/opt/${_pkgname}/icon

    # desktop entry
    install -Dm644 ${pkgdir}/opt/${_pkgname}/EasyEDA.dkt \
                   ${pkgdir}/usr/share/applications/${_pkgname}.desktop

    sed -i 's|/opt/easyeda/icon/icon_128x128.png|easyeda|g' \
        ${pkgdir}/usr/share/applications/${_pkgname}.desktop
    sed -i 's|/opt/easyeda/||g' \
        ${pkgdir}/usr/share/applications/${_pkgname}.desktop
    rm -rf ${pkgdir}/opt/${_pkgname}/EasyEDA.dkt

    # soft link
    install -dm755 ${pkgdir}/usr/bin
    ln -s /opt/${_pkgname}/${_pkgname} ${pkgdir}/usr/bin/${_pkgname}
    chmod 755 ${pkgdir}/opt/${_pkgname}/${_pkgname}

    # LICENSE
    install -Dm644 LICENSE-$pkgver.html ${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.html
}
