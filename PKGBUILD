# Maintainer: Sokoloft <sokoloft nospamat protonmail nospamdot com>

pkgname=firemix-bin
_pkgname="${pkgname%-bin}" # Removes trailing "-bin"
pkgver=0.2.5
pkgrel=1
pkgdesc="Modern Linux FireWire Audio Interface Mixer"
arch=("x86_64")
url="https://github.com/rusk911/firewire-mixer"
license=("GPL-3.0-only")
makedepends=("gendesk")
depends=("fuse2")
options=("!strip" "!debug")
noextract=("FireMix_${pkgver}_amd64.AppImage")
provides=("${pkgname}")


source=("FireMix_${pkgver}_amd64.AppImage::https://github.com/rusk911/firewire-mixer/releases/download/v${pkgver}/FireMix_${pkgver}_amd64.AppImage"
        "firemix.svg::https://raw.githubusercontent.com/rusk911/firewire-mixer/refs/heads/main/src-tauri/icons/firemix.svg"
)

sha512sums=('8650a82cff9c32d13261922ccac433238f2710089fe6c8167463cdae4ccb7c1580b14924530cd3732629a31702986983c782857d629781179ebedf1fd35596eb'
            '41daae964436fdfc8821fe8db958c899bc8014386f9063b5fe0ba0357b47f2a471a7bf9e95a32f033d41e203224a38cda6100ca6f6718a2b21c63e5285cb75b3')
b2sums=('0dad1c661e001443ae1d49ffb18fe7b2615630dcdae5fa833fdfc9fe0e2bdc435d00ab289903211d49fc420453ea4e1efe3c5e585b50270fafb9a5a074bbd418'
        'e503900b974f978970f6c1ec56ebfac6f66926b163e680556c7ce143d0a54d5215d8a28f4b5b534675ecb56e43ea26a525db13608fafef28eb3fcbec8dbface1')


prepare() {
    gendesk -n -f \
        --pkgname "${_pkgname}" \
        --pkgdesc "${pkgdesc}" \
        --exec "${_pkgname}" \
        --name "FireMix" \
        --icon "${_pkgname}" \
        --categories "AudioVideo;Audio;" \
        --terminal=false \
        --custom="Keywords=Mixer;FireMix;FireWire;"
}

package() {
    install -Dm755 "FireMix_${pkgver}_amd64.AppImage" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
    install -Dm644 "firemix.svg" "${pkgdir}/usr/share/pixmaps/${_pkgname}.svg"
}
