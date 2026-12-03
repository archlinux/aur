# Maintainer: Ellipsus GmbH <support at ellipsus dot com>

pkgname=ellipsus-bin
pkgver=0.1.13
pkgrel=1
pkgdesc='Write like a human'
arch=('any')
url='https://ellipsus.com'
license=('LicenseRef-Ellipsus')
depends=(
  'electron45'
  'hicolor-icon-theme'
  'libnotify'
  'libsecret'
  'xdg-utils'
)
optdepends=('gnome-keyring: a Secret Service to keep the session in')
provides=('ellipsus')
conflicts=('ellipsus')
_deb="ellipsus_${pkgver}_amd64.deb"
source=(
  "https://apt.ellipsus.com/pool/main/${_deb}"
  'ellipsus.sh'
  'terms-of-service.txt'
)
noextract=("${_deb}")
sha256sums=('19f912010b89e8ef8bda9954d54f7026bcbbf6049a0c5bee96a4961844fd634b' '991c2e7aca178ad65c0d4b6f88adcc938410a9b20ba7b4e6098d82d408d9f969' 'f79d63fa6be411cb07016ffd1120ae93f1ac7f0db17ad648bb3414e5f21a47c0')

prepare() {
  mkdir -p deb
  bsdtar -xOf "${_deb}" data.tar.xz | bsdtar -xf - -C deb
}

package() {
  install -dm755 "${pkgdir}/usr/share/ellipsus"
  cp -a deb/usr/lib/ellipsus/resources/app "${pkgdir}/usr/share/ellipsus/app"
  install -Dm755 ellipsus.sh "${pkgdir}/usr/bin/ellipsus"
  install -Dm644 deb/usr/share/applications/com.ellipsus.app.desktop -t "${pkgdir}/usr/share/applications"
  cp -a deb/usr/share/icons "${pkgdir}/usr/share/icons"
  install -Dm644 terms-of-service.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
