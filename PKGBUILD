# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kanzo-bin
pkgver=0.4.3
pkgrel=1
pkgdesc="Self-hosted, shareable kanban board for humans and AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/emanuele-em/kanzo"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/kanzo-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/kanzo-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('28dc8a84c1fb066a40bed09e4da4d6d857160b10f262786c121380756888299d')
sha256sums_aarch64=('32004867bd9ecd8662f4ef8167f7f965afa5cf685f89847945067188aeba06fb')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="kanzo-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="kanzo-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/kanzo" "${pkgdir}/usr/bin/kanzo"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
