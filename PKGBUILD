# Maintainer: meanlint <meanlint@outlook.com>
pkgname=steamrollbackr-lite-bin
_pkgname=steamrollbackr-lite
pkgver=0.1.5
pkgrel=1
pkgdesc="Linux GUI utility to roll back the Steam client and lock or unlock updates"
arch=('x86_64')
url="https://github.com/foodiemonster/SteamRollbackrLite"
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc')
optdepends=(
    'steam: native Steam client support'
    'flatpak: Steam Flatpak support'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-linux-x86_64.tar.gz")
sha256sums=('20a32b7f2f9f0a4dd0697d4a781681e02f0d1de0ad55cf2bc0d9b1635756c867')

package() {
    install -Dm755 "${srcdir}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 "${srcdir}/${_pkgname}.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"

    install -dm755 "${pkgdir}/usr/share/applications"
    sed '/^#!/d' "${srcdir}/${_pkgname}.desktop" \
        > "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
    chmod 0644 "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

    install -Dm644 "${srcdir}/README.md" \
        "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 "${srcdir}/README.md" \
        "${pkgdir}/usr/share/licenses/${pkgname}/README.md"
}
