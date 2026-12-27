# Maintainer: Caitlyn Williams <caitlyn.williams@proton.me>

_pkgname=prospect-mail
pkgname=${_pkgname}-electron
pkgver=1.3.3
pkgrel=1
pkgdesc="Prospect Mail is an Outlook Electron desktop application for the new design."
arch=('any')
url="https://github.com/julian-alarcon/prospect-mail"
license=('MIT')
depends=('electron44' 'hicolor-icon-theme' 'bash')
optdepends=()
conflicts=(${_pkgname})
provides=($_pkgname=$pkgver)
# install="${pkgname}.install"
source=("prospect-mail.sh"
        "LICENSE::https://github.com/julian-alarcon/prospect-mail/raw/refs/tags/v${pkgver}/LICENSE"
        "${_pkgname}-${pkgver}.pacman::https://github.com/julian-alarcon/prospect-mail/releases/download/v${pkgver}/prospect-mail-${pkgver}.pacman")

sha256sums=('6cb772809b019f0f4433e70a926030e1c76f923417f4b382d26774c405b25156'
            'd0e5830cefea162e44ae617ea67300234f69b9fc9c2c9e220ad2b56f9cc189df'
            'a1b14e5463ad30a19237fed39814363185fb0267a3d8b70b0900e5098cb3519f')

prepare() {
  sed -i 's|Exec="/opt/Prospect Mail/prospect-mail" %U|Exec=prospect-mail %U|' "${srcdir}/usr/share/applications/prospect-mail.desktop"
}

package() {
  cp -ar "${srcdir}/usr" "${pkgdir}/usr"
  install -Dm755 "${srcdir}/prospect-mail.sh" "${pkgdir}/usr/bin/prospect-mail"
  install -Dm644 "${srcdir}/opt/Prospect Mail/resources/app.asar" -t "${pkgdir}/opt/${_pkgname}/"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
