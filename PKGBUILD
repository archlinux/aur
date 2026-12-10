# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ntoseye-bin
pkgver=0.54.0
pkgrel=1
pkgdesc="WinDbg-like Windows kernel debugger for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/dmaivel/ntoseye"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/ntoseye-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/ntoseye-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('0d2b4c17bcc8ee6503db42126bc1313bbfe7bea3e31df62dbbeb166019ea0238')
sha256sums_aarch64=('7354f7e55a639a459b27bd2e2e12acc02bd40f83dbfa57a42d91fd4784fa5483')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ntoseye-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="ntoseye-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/ntoseye" "${pkgdir}/usr/bin/ntoseye"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
