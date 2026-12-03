# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pepe-bin
pkgver=0.61.1
pkgrel=1
pkgdesc="Fast HTTP load testing tool with a live terminal dashboard"
arch=('x86_64' 'aarch64')
url="https://github.com/omarmhaimdat/pepe"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/pepe-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/pepe-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('f0f2ecce511937cfdecea8b3f0e98196da174593e4c974dc9b73d59bb027786e')
sha256sums_aarch64=('df8eefd1051602e240301775541eabc3ecc1c994d23fa0086c33c4c22a72196e')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pepe-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pepe-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/pepe" "${pkgdir}/usr/bin/pepe"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
