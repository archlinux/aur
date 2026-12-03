# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=faynosync-bin
pkgver=2.10.2
pkgrel=1
pkgdesc="Self-hosted update server for desktop apps"
arch=('x86_64' 'aarch64')
url="https://github.com/ku9nov/faynoSync"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('71c2a5275f0ee745c4271d2cb2bdb91fbdc6c36c673de7acfdeb98d0b0cd5e95')
sha256sums_aarch64=('cf16d9a519ddefa76a5300d7d6c95890743fc6c3e09f46867d15526b719117be')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="faynoSync_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="faynoSync_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/faynoSync" "${pkgdir}/usr/bin/faynoSync"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
