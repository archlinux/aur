# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=spoofdpi-bin
_pkgname=SpoofDPI
__pkgname=${pkgname%-bin}
pkgver=1.8.2
pkgrel=1
pkgdesc='A simple and fast anti-censorship tool written in Go'
arch=(x86_64 armv7h aarch64)
url='https://github.com/xvzc/SpoofDPI'
license=('Apache-2.0')
provides=("${__pkgname}")
conflicts=("${__pkgname}")
# backup=(etc/spoofdpi.toml)
options=(!debug)
source=(
  "${__pkgname}.service"
)
source_x86_64=("${url}/releases/download/v${pkgver}/${__pkgname}_${pkgver}_linux_x86_64.tar.gz")
source_armv7h=("${url}/releases/download/v${pkgver}/${__pkgname}_${pkgver}_linux_arm.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${__pkgname}_${pkgver}_linux_arm64.tar.gz")
sha256sums=('5143220d0ef59006190af4a838cb029a31512f3056a100d8b22233dd46376041')
sha256sums_x86_64=('14229f199b098c704d02a53be54c7eb738e5cec33432e2cfea95343b6f3dbef1')
sha256sums_armv7h=('a9162d8d5840b9f3fa61e7dec4456dc03a9d9175e92ec9a60bbb5acdc76261b1')
sha256sums_aarch64=('bab5489ab0c862db963e61fe6c15163804a66fa634387659366be40a1ce45464')

package() {
  cd "${srcdir}"

  install -Dm755 "${__pkgname}" "${pkgdir}/usr/bin/${__pkgname}"
  install -Dm644 "${srcdir}/${__pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${__pkgname}.service"
}
