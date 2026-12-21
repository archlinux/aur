# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=martty-bin
pkgver=0.3.4
pkgrel=1
pkgdesc="An extensible Rust/ratatui terminal client for DeepSeek Harness and ACP-compatible coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/openma-ai/Martty"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/openma-martty-linux-x64-${pkgver}.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/openma-martty-linux-arm64-${pkgver}.tgz")
sha256sums_x86_64=('893f10a7bc0c98d287e05d93b7a98ba0d268917026f1175f80f2f1e8c36f953c')
sha256sums_aarch64=('992a86033af98af5050cfb78c85133e4261b56792d343d9226969f8105122128')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="package" ;;
    aarch64) _dir="package" ;;
  esac
  cd "$_dir"
  install -Dm755 "bin/martty" "${pkgdir}/usr/bin/martty"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
