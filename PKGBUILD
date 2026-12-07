# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=git-sumi-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Configurable commit message linter"
arch=('x86_64' 'aarch64')
url="https://github.com/welpo/git-sumi"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/git-sumi-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/git-sumi-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('eb18bb8b25a0e6771b65088a4cfebab5abaa89daf25fc7195979f70278193329')
sha256sums_aarch64=('2b2c5bc92dc14248124d348c18ef75b68fc51a61661424dd314dc50ba4b27d41')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="git-sumi-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="git-sumi-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/git-sumi" "${pkgdir}/usr/bin/git-sumi"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
