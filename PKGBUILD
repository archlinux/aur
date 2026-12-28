# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=holyarrs-bin
pkgver=1.4.16
pkgrel=1
pkgdesc="One self-hosted app for your shows, movies and music"
arch=('x86_64' 'aarch64')
url="https://github.com/HolyArrs/HolyArrs"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/holyarrs_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/holyarrs_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('1806a853cabc7b053022d0bc95faa2fb3b581fd286de5bb15298f6fa08eeca72')
sha256sums_aarch64=('b97617f1673fdae9785c427d933d6455e7975e53745cf7fd55039f953b84cebc')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="holyarrs_${pkgver}_linux_amd64" ;;
    aarch64) _dir="holyarrs_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/holyarrs" "${pkgdir}/usr/bin/holyarrs"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
