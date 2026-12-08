# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fast-anything-bin
pkgver=1.8.1
pkgrel=1
pkgdesc="Don't rewrite it in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/EL4CTEO/fast-anything"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fast-anything-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fast-anything-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d626c1710a31e54518a0e20e1ec98098bbe665ee51fc0af3279af2654a973be0')
sha256sums_aarch64=('a145102876c6bfb23b715f20d0537732d247081727d11bb5cc5fdc1121b4076a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="fast-anything-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="fast-anything-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/fast-anything" "${pkgdir}/usr/bin/fast-anything"
  install -Dm644 "${_dir}"/LICENSE-{MIT,APACHE} -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
