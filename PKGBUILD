# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cadmpeg-bin
pkgver=0.7.12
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
sha256sums_x86_64=('1ab3e529f02161066b0e8d27022bb9d768c640ae2a4800f5a186c3e02aa752f0')
sha256sums_aarch64=('7b23ae89a206b5c27f696050a3d9711aa129a3f5b50f6f37fc462189024b2270')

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
