# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ecschedule-bin
pkgver=0.21.3
pkgrel=1
pkgdesc="Manage Amazon ECS scheduled tasks"
arch=('x86_64' 'aarch64')
url="https://github.com/Songmu/ecschedule"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ecschedule_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ecschedule_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('6e50c1dae9b8d6ffe5487778c76012b93ab34394e61633a2321c33b0427fce10')
sha256sums_aarch64=('b56cc15d95d3c8a2bb26f815987af681bf347ff1d88ff39293fccee19ee34ba4')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ecschedule_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="ecschedule_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/ecschedule" "${pkgdir}/usr/bin/ecschedule"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
