# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cadmpeg-bin
pkgver=0.7.18
pkgrel=1
pkgdesc="Convert between CAD formats"
arch=('x86_64' 'aarch64')
url="https://github.com/cadmpeg/cadmpeg"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/cadmpeg-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/cadmpeg-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('acf80de78bcf58bc7c953d5e0e7f23372062341a6c3d1871b3b991d2866c09a4')
sha256sums_aarch64=('af57b2b1d11ffc42adacc41e41b9c5de12e0b94943681c0ceb1cc419dbe5f8d8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cadmpeg-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cadmpeg-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cadmpeg" "${pkgdir}/usr/bin/cadmpeg"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-docs" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
