# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nzbfast-bin
pkgver=1.11.0
pkgrel=1
pkgdesc="Fast Usenet downloader"
arch=('x86_64' 'aarch64')
url="https://github.com/nzbfast/nzbfast"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nzbfast-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nzbfast-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('6bdea8a44cf69c21888af602bcd80a2289a1201faa12e9bf1a7f05ced816e714')
sha256sums_aarch64=('3961b61578c1fa7a4b1da1e91c2b488d90c57be9045e5e337c7c81827a61712e')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nzbfast-${pkgver}-linux-x64" ;;
    aarch64) _dir="nzbfast-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/nzbfast" "${pkgdir}/usr/bin/nzbfast"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
