# Maintainer: Patrick Mang <aur at patrickmang dot de>
# Contributor: Marie Piontek <marie@kaifa.ch>

pkgname=tidal-hifi
pkgver=9.1.0
pkgrel=1
pkgdesc="The web version of Tidal running in electron with hifi support thanks to widevine."
arch=(x86_64)
url="https://github.com/Mastermindzh/tidal-hifi"
license=("custom:MIT")
depends=(libxss nss gtk3 alsa-lib)
makedepends=("nodejs>=24" npm libxcrypt-compat python)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Mastermindzh/tidal-hifi/archive/refs/tags/${pkgver}.tar.gz"
        "tidal-hifi.desktop")
sha256sums=('f4c3690fbad3c8b2b30a4ef785b5550c09dd5a0ce90c6402e31ebeefefef053c'
            '7e3b485443be639c8c13964b94ce20e7df3ba54463c3f0dcf5883a29297d21e3')

build() {
  cd "tidal-hifi-${pkgver}"

  npm install --allow-git=all
  npm run build-unpacked
}

package() {
  cd "tidal-hifi-${pkgver}"

  install -d "${pkgdir}/opt/tidal-hifi/" "${pkgdir}/usr/bin"

  cp -r dist/linux-unpacked/* "${pkgdir}/opt/tidal-hifi/"
  chmod +x "${pkgdir}/opt/tidal-hifi/tidal-hifi"

  ln -s "/opt/tidal-hifi/tidal-hifi" "${pkgdir}/usr/bin/tidal-hifi"

  install -Dm644 "assets/icon.png" "${pkgdir}/usr/share/pixmaps/tidal-hifi.png"
  install -Dm644 "${srcdir}/tidal-hifi.desktop" -t "${pkgdir}/usr/share/applications"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
