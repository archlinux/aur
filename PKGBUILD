# Maintainer: arjan5 <aur@anymore.nl>
# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Maintainer: Mark Collins <tera_1225 hat hotmail ðot com>

_pkgname=ntfy
pkgname=${_pkgname}sh-bin
pkgver=2.38.4
pkgrel=1
pkgdesc="Send push notifications to your phone or desktop (upstream bin)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/binwiederhier/ntfy"
license=(
  'GPL-2.0-only'
  'Apache-2.0'
)
depends=()
makedepends=()
provides=("${_pkgname}")
conflicts=("${_pkgname}")
backup=(
  'etc/ntfy/client.yml'
  'etc/ntfy/server.yml'
)
options=(!debug !strip) # not needed as this is binary
source=("${_pkgname}.sysusers")
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm64.tar.gz")
source_armv7h=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_armv7.tar.gz")
sha256sums=('0799a140256072b350b56c1b2db5fc21c94c6992277d6d1364c28ddf7058cc8f')
sha256sums_x86_64=('067d17fda524519d44ed7b416739ee0e91ee6e6f35f1f403d66d0f9b42947ebe')
sha256sums_aarch64=('1e381f852f231a08e6f989dc9a6c6450017bbc092bf53da4b915a4ee68a354a7')
sha256sums_armv7h=('e60047373dab1332971398b9419441fb83e556c50273a060950d0ac9713e41d7')

package() {
  case "${CARCH}" in
    "x86_64")
      cd "${srcdir}/${_pkgname}_${pkgver}_linux_amd64/"
      ;;
    "aarch64")
      cd "${srcdir}/${_pkgname}_${pkgver}_linux_arm64/"
      ;;
    "armv7h")
      cd "${srcdir}/${_pkgname}_${pkgver}_linux_armv7/"
      ;;
  esac
  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "client/${_pkgname}-client.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}-client.service"
  install -Dm644 "client/client.yml" "${pkgdir}/etc/ntfy/client.yml"
  install -Dm644 "client/user/${_pkgname}-client.service" "${pkgdir}/usr/lib/systemd/user/${_pkgname}-client.service"
  install -Dm644 "server/${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
  install -Dm644 "server/server.yml" "${pkgdir}/etc/ntfy/server.yml"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "../${_pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${_pkgname}.conf"
}
