# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=croft-bin
pkgver=0.2.258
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
sha256sums_x86_64=('85381f53c933592d62739ce8db039c7015234489e136e5ed5a7c2e190e56a9af')
sha256sums_aarch64=('2becbe0c0c3bc7567f809ccd3daa10e3ce9136464815724c40f83854b586bd6e')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="croft-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="croft-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/croft" "${pkgdir}/usr/bin/croft"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
