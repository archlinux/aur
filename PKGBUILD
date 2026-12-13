# Maintainer: Patrick Mang <aur at patrickmang dot de>
# Contributor: Ain Ruiz Dorado <maxain201 at gmail dot com>

pkgname=tidal-hifi-tidaluna
pkgver=9.0.1
_tidalunaver=1.25.0-beta
pkgrel=2
pkgdesc="The web version of Tidal running in electron with hifi support thanks to widevine (with TidaLuna client mod)."
conflicts=("tidal-hifi")
arch=(x86_64)
url="https://github.com/Mastermindzh/tidal-hifi"
license=("custom:MIT")
depends=(libxss nss gtk3)
makedepends=("nodejs>=24" npm libxcrypt-compat python unzip git pnpm)
source=("tidal-hifi-${pkgver}.tar.gz::https://github.com/Mastermindzh/tidal-hifi/archive/refs/tags/${pkgver}.tar.gz"
        "git+https://github.com/Inrixia/TidaLuna.git#tag=${_tidalunaver}"
        "tidal-hifi-tidaluna.desktop")
sha256sums=('771adb3a4a01898f927b85266f240923a2a0b183aa6054c05738450654213d97'
            '1b5dc4ed888cb0210068ff4414800a9b11beff5e4b0770b0ef7811a9e6abbd63'
            '8fe1352dae97c301bf63be9419e56c9775683e124b0218e118f020588d95565b')

build() {
    cd "${srcdir}/TidaLuna"
    pnpm install
    pnpm run build

    cd "${srcdir}/tidal-hifi-${pkgver}"
    npm install --allow-git=all
    npm run build-unpacked

    cd "${srcdir}"
    mv --verbose \
        "${srcdir}/tidal-hifi-${pkgver}/dist/linux-unpacked/resources/app.asar" \
        "${srcdir}/tidal-hifi-${pkgver}/dist/linux-unpacked/resources/original.asar"
    mkdir -p \
        "${srcdir}/tidal-hifi-${pkgver}/dist/linux-unpacked/resources/app"
    mv --verbose \
        "${srcdir}/TidaLuna/dist/"* \
        "${srcdir}/tidal-hifi-${pkgver}/dist/linux-unpacked/resources/app"
}

package() {
    cd "tidal-hifi-${pkgver}"

    install -d "${pkgdir}/opt/tidal-hifi/" "${pkgdir}/usr/bin"

    cp -r dist/linux-unpacked/* "${pkgdir}/opt/tidal-hifi/"
    chmod +x "${pkgdir}/opt/tidal-hifi/tidal-hifi"

    ln -s "/opt/tidal-hifi/tidal-hifi" "${pkgdir}/usr/bin/tidal-hifi"

    install -Dm644 "assets/icon.png" "${pkgdir}/usr/share/pixmaps/tidal-hifi.png"
    install -Dm644 "${srcdir}/tidal-hifi-tidaluna.desktop" -t "${pkgdir}/usr/share/applications"
    install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
