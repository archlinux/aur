# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ccteam-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Run coding agents from different vendors as one team, steered from Telegram, Lark or a browser"
arch=('x86_64' 'aarch64')
url="https://github.com/firstintent/ccteam"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ccteam-v${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ccteam-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('fa64634a1654a727b8d0538c058436de47c34daf6c20837cc50207a255b9aac0')
sha256sums_aarch64=('cc4a4067f5c4c73b355cd9851567be372534c064b05e9ff20979b1bea8c7bc25')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ccteam-v${pkgver}-linux-x64" ;;
    aarch64) _dir="ccteam-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/ccteam" "${pkgdir}/usr/bin/ccteam"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
