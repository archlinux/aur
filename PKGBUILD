# Maintainer: Ellipsus GmbH <support at ellipsus dot com>

pkgname=ellipsus-bin
pkgver=0.1.19
pkgrel=1
pkgdesc='Write like a human'
arch=('any')
url='https://ellipsus.com/'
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
sha256sums=('b19d238a83297c6fb59d241d45e147abf1bc8537c06b2852a78a59448a64e4f9' '3abe1daca234bdd4a2b1f4e021990f6259bee4afdc380c6454333f20a6ff7c53' 'f79d63fa6be411cb07016ffd1120ae93f1ac7f0db17ad648bb3414e5f21a47c0')

prepare() {
  mkdir -p deb
  bsdtar -xOf "${_deb}" data.tar.xz | bsdtar -xf - -C deb
}

package() {
  install -dm755 "${pkgdir}/usr/share/ellipsus"
  install -Dm644 deb/usr/lib/ellipsus/resources/app.asar -t "${pkgdir}/usr/share/ellipsus"
  printf aur > "${pkgdir}/usr/share/ellipsus/packaging"
  install -Dm755 ellipsus.sh "${pkgdir}/usr/bin/ellipsus"
  install -Dm644 deb/usr/share/applications/com.ellipsus.app.desktop -t "${pkgdir}/usr/share/applications"
  cp -a deb/usr/share/icons "${pkgdir}/usr/share/icons"
  install -Dm644 terms-of-service.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
