# Maintainer: Federico Bologni <bologni.federico@inwd.org>

pkgname=nitrokey-app2-bin
_pkgname=nitrokey-app2
pkgver=2.8.0
pkgrel=1
pkgdesc='Nitrokey management application for Nitrokey 3 devices (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/Nitrokey/nitrokey-app2'
license=('Apache-2.0')
depends=('pcsclite' 'hicolor-icon-theme')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("com.nitrokey.nitrokey-app2.desktop::${url}/raw/v${pkgver}/meta/com.nitrokey.nitrokey-app2.desktop"
        "com.nitrokey.nitrokey-app2.svg::${url}/raw/v${pkgver}/meta/nk-app2.svg"
        "com.nitrokey.nitrokey-app2.metainfo.xml::${url}/raw/v${pkgver}/meta/com.nitrokey.nitrokey-app2.metainfo.xml")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/nitrokey-app2-v${pkgver}-x64-linux-binary")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/nitrokey-app2-v${pkgver}-arm64-linux-binary")
sha256sums=('88802ee880355c1a278ea19526201e826c552c5698ebae949b845da938b1bd71'
            '0b7d212649720d825ee1449638df22cafa9fd6ea2ef03d566bdbe13e7cd4dd80'
            'e1ad1565fa8f3ececda753eb7addb80f61d993525c839187032feeb924f1c945')
sha256sums_x86_64=('e439bed8b5f2b9510a7fdeb5fb8e2b9aeb2d7b937019243cfb8ca7bb5ca2eee9')
sha256sums_aarch64=('1ebde7fee189265202120a1f2c05c55a1f07026bb849f0449b6de9533f1e23e2')

package() {
    install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 "com.nitrokey.nitrokey-app2.desktop"      "${pkgdir}/usr/share/applications/com.nitrokey.nitrokey-app2.desktop"
    install -Dm644 "com.nitrokey.nitrokey-app2.svg"          "${pkgdir}/usr/share/icons/hicolor/scalable/apps/com.nitrokey.nitrokey-app2.svg"
    install -Dm644 "com.nitrokey.nitrokey-app2.metainfo.xml" "${pkgdir}/usr/share/metainfo/com.nitrokey.nitrokey-app2.metainfo.xml"
}
