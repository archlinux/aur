# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=helix-trainer-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Master Helix editor keybindings through interactive practice"
arch=('x86_64' 'aarch64')
url="https://github.com/bug-ops/helix-trainer"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/helix-trainer-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/helix-trainer-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('39c0857995a8db4b93dc748499119b2b7f2b293e9d85fd8930bbaa6de89485a9')
sha256sums_aarch64=('41438954e08a2b93b7658fc346186e1283f44f01882d9a08f5f2c48c4868bde5')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="helix-trainer-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="helix-trainer-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/helix-trainer" "${pkgdir}/usr/bin/helix-trainer"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
