# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>

pkgname=dbml-ui-bin
_pkgname=${pkgname%-bin}
pkgver=1.0.0
pkgrel=2
pkgdesc='Database schema diagram editor using DBML'
arch=(x86_64)
url='https://github.com/BoilingSoup/DBML-UI'
license=('MIT')
depends=(
  libgcc
  glibc
  hicolor-icon-theme
  gtk3
)
options=('!lto' '!debug')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64-linux.tar.gz")
sha256sums=('1d57ecf31bcbd868bef9bc1dd0dddea16bb32b4367e2bcdee43b4c39156c0849')

package() {
  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  cp -a usr "${pkgdir}"
  install -Dm644 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
}
