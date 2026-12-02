# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pando-cli-bin
pkgver=0.11.2
pkgrel=1
pkgdesc="Git worktree manager that gives each branch its own worktree, dev server and database"
arch=('x86_64' 'aarch64')
url="https://github.com/mertkaradayi/pando"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'pando' 'pando-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/pando-cli-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/pando-cli-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('4398c21837ddcfe087f1426391fbd905262b845af323c9817bd1f6cd010cca7d')
sha256sums_aarch64=('e5b2c9a4bfeb99f5b1f9d89226d3a7e5d7d0043a9b7b17ad63513849dc17619a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pando-cli-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pando-cli-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/pando" "${pkgdir}/usr/bin/pando"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
