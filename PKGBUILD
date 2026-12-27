# Maintainer: Ramazan <YalvacRamazan@github.com>
pkgname=petbottle-bin
pkgver=0.1.15.r97.g0f8ce76
_appver=0.1.15
_release_tag="v${pkgver}"
pkgrel=1
pkgdesc="Yerel not uygulamasi"
arch=('x86_64')
url="https://github.com/YalvacRamazan/Petbottle-public"
license=('Apache-2.0' 'LGPL')
provides=('petbottle')
conflicts=('petbottle')
depends=('gtk3' 'webkit2gtk-4.1' 'libappindicator-gtk3')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.deb::https://github.com/YalvacRamazan/Petbottle-public/releases/download/${_release_tag}/petbottle_${_appver}_amd64.deb"
        "${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/YalvacRamazan/Petbottle-public/${_release_tag}/LICENSE"
        "${pkgname}-${pkgver}-NOTICE::https://raw.githubusercontent.com/YalvacRamazan/Petbottle-public/${_release_tag}/NOTICE")
sha256sums=('aac10df83814af1103a59125146fbf39a90f5ef197df23bab07520d371cf4b55'
            'c03f28748a6623bf525d22774a99d82e510e00f8ae1911ad1f199909b2f832b2'
            'b348337202807b86e98a5737da09d74dc193488b7a5fd68ba8a22f9fd90fc5ae')

package() {
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

    mv "${pkgdir}/usr/bin/petbottle" "${pkgdir}/usr/bin/petbottle-bin"

    cat <<'WRAPPER' > "${pkgdir}/usr/bin/petbottle"
#!/bin/sh
export WEBKIT_DISABLE_DMABUF_RENDERER=1
exec /usr/bin/petbottle-bin "$@"
WRAPPER

    chmod 755 "${pkgdir}/usr/bin/petbottle"
    chmod 755 "${pkgdir}/usr/bin/petbottle-bin"

    # Install license and notice
    install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/${pkgname}-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}