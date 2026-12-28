# Maintainer: Ramazan <YalvacRamazan@github.com>
pkgname=petbottle-bin
pkgver=0.1.15.r101.ge93b7b2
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
sha256sums=('559d7fd105e8eed6e93726a47ab83cd895f78f5f4484149dce1b355b73e6c2da'
            'c03f28748a6623bf525d22774a99d82e510e00f8ae1911ad1f199909b2f832b2'
            'b348337202807b86e98a5737da09d74dc193488b7a5fd68ba8a22f9fd90fc5ae')

package() {
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

    mv "${pkgdir}/usr/bin/petbottle" "${pkgdir}/usr/bin/petbottle-bin"

    cat <<'WRAPPER' > "${pkgdir}/usr/bin/petbottle"
#!/bin/sh
# Preserve WebKitGTK GPU hardware acceleration while avoiding NVIDIA Wayland explicit-sync stalls/crashes
if [ -e /dev/nvidiactl ] && [ -z "${__NV_DISABLE_EXPLICIT_SYNC+x}" ]; then
  export __NV_DISABLE_EXPLICIT_SYNC=1
fi
exec /usr/bin/petbottle-bin "$@"
WRAPPER

    chmod 755 "${pkgdir}/usr/bin/petbottle"
    chmod 755 "${pkgdir}/usr/bin/petbottle-bin"

    # Install license and notice
    install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/${pkgname}-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}