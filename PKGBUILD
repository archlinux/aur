# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=safe-anything-bin
pkgver=1.2.1
pkgrel=1
pkgdesc="Security scanner for code vulnerabilities, secrets, configs and dependencies"
arch=('x86_64' 'aarch64')
url="https://github.com/erkamyaman/safe-anything"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/safe-anything-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/safe-anything-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('06ab9950c8e3d6441f31d01a0f4fa19c7652b4f46f90c12108bf47acfdacbe50')
sha256sums_aarch64=('8833d77ec1aed1bc8d5b5fa7d3823b2616fb4515f93a8adf5b7b2302b4dcd2cc')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="safe-anything-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="safe-anything-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/safe-anything" "${pkgdir}/usr/bin/safe-anything"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
