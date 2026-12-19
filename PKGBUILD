# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nysm-bin
pkgver=0.3.4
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
sha256sums_x86_64=('897be59f305c438b0a6af53d109e8460cbabf86e2e79dd77bd86c440edc7c085')
sha256sums_aarch64=('b70e9eef4f0ea40ec9a39c6f2f7ace62fe07f8d94bd5e3f21ac87299dab991b7')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nysm-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="nysm-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/nysm" "${pkgdir}/usr/bin/nysm"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
