# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-purge-bin
pkgver=0.2.41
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
sha256sums_x86_64=('7a89a26fdf47d8974f72fd6d32fd79befd9315b68b0c2d0a7d929db85e00bfb8')
sha256sums_aarch64=('5d20782a7634553aef58bd00a27fd1ea1c4a39eee2fa0fdf701d41c2d8db3997')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="agent-purge-${pkgver}-linux-x64" ;;
    aarch64) _dir="agent-purge-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/agent-purge" "${pkgdir}/usr/bin/agent-purge"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
