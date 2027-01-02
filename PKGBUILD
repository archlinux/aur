# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=croft-bin
pkgver=0.2.351
pkgrel=1
pkgdesc="VS Code-style terminal UI editor"
arch=('x86_64' 'aarch64')
url="https://github.com/vitali87/croft"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/croft-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/croft-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('00f01443a899eca1e39038dd2f8f0c9db995143898717c5bd69caa9e449a7232')
sha256sums_aarch64=('03b6790fc068c6e1301a436f67a16720fd32b2e01285fb3308d4ae3e96255cc3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="croft-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="croft-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/croft" "${pkgdir}/usr/bin/croft"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
