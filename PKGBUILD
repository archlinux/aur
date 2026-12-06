# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ssd-benchmark-bin
pkgver=1.2.4
pkgrel=1
pkgdesc="Simple benchmark of disk write performance"
arch=('x86_64' 'aarch64')
url="https://github.com/sassman/ssd-benchmark-rs"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/ssd-benchmark-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/ssd-benchmark-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('4a10bb11f1390fe97c34e2e2b91c594bfeb89572d2fad5ce1ef9bcfc0cad8117')
sha256sums_aarch64=('03ff2879539621ad9e883ea4d80df6ed0d388c30f8accf82839366df1e808bab')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ssd-benchmark-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="ssd-benchmark-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/ssd-benchmark" "${pkgdir}/usr/bin/ssd-benchmark"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
