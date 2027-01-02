# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pogocache-bin
pkgver=1.3.3
pkgrel=1
pkgdesc="Low-latency, CPU-efficient caching server"
arch=('x86_64' 'aarch64')
url="https://github.com/tidwall/pogocache"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pogocache-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pogocache-linux-arm64.tar.gz")
sha256sums_x86_64=('f70cc479b2fd58a4dc96116c73984f4c684a57a0a128530f838eb97ffe6dc6be')
sha256sums_aarch64=('0e8f213e6155d83f03419925e5d4d67653318f26045c84c2fd16067bf454d3b9')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pogocache-linux-amd64" ;;
    aarch64) _dir="pogocache-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/pogocache" "${pkgdir}/usr/bin/pogocache"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
