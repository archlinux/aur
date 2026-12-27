# Maintainer: Ramazan <YalvacRamazan@github.com>
pkgname=petbottle-bin
pkgver=0.1.15
_tag_sha=534dcd4
_release_tag="v${pkgver}-${_tag_sha}"
pkgrel=3
pkgdesc="Yerel not uygulamasi"
arch=('x86_64')
url="https://github.com/YalvacRamazan/Petbottle-public"
license=('Apache-2.0' 'LGPL')
provides=('petbottle')
conflicts=('petbottle')
depends=('gtk3' 'webkit2gtk-4.1' 'libappindicator-gtk3')
source=("${pkgname}-${pkgver}-${_tag_sha}.deb::https://github.com/YalvacRamazan/Petbottle-public/releases/download/${_release_tag}/petbottle_${pkgver}_amd64.deb"
        "${pkgname}-${_release_tag}-LICENSE::https://raw.githubusercontent.com/YalvacRamazan/Petbottle-public/${_release_tag}/LICENSE"
        "${pkgname}-${_release_tag}-NOTICE::https://raw.githubusercontent.com/YalvacRamazan/Petbottle-public/${_release_tag}/NOTICE")
sha256sums=('0d3a6858521d01cf40e39586f7699ffecf31a75ec8e30b8a6d30402180ff0ebc'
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
    install -Dm644 "${srcdir}/${pkgname}-${_release_tag}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/${pkgname}-${_release_tag}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}