# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nysm-bin
pkgver=0.3.5
pkgrel=1
pkgdesc="Manage cloud secret manager secrets from the command line"
arch=('x86_64' 'aarch64')
url="https://github.com/endoze/nysm"
license=('MIT')
depends=('glibc' 'libgcc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/nysm-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/nysm-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('d1ffe31320307773342cd05acaefdc84e121da434f1ab4ebc7af998f264234df')
sha256sums_aarch64=('b1a02cb55cfcf087b23a3693c635efcea7c63be79b8f4151163cc00bf987b112')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nysm-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="nysm-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/nysm" "${pkgdir}/usr/bin/nysm"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
