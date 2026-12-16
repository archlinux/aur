# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-purge-bin
pkgver=0.2.43
pkgrel=1
pkgdesc="One persona, many coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/ZiChuanLan/agent-purge"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agent-purge-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agent-purge-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('be90f0219523f5090124a3bfd0fba990e5d82fce49039eda324631c013664ba1')
sha256sums_aarch64=('fa7b99bdd4ad9b726a127cfd7fb1501d7ddc1571b11808136a8bf0b82df1dd42')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="agent-purge-${pkgver}-linux-x64" ;;
    aarch64) _dir="agent-purge-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/agent-purge" "${pkgdir}/usr/bin/agent-purge"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
