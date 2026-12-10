# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fast-anything-bin
pkgver=1.8.2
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
sha256sums_x86_64=('b7922d207f9cd6a523d91a45a9f065d154e7d45ebc42f8c3ef4e6e5e3fcfc88f')
sha256sums_aarch64=('c93a915b3c1338b3f6aeb989979887809e2e94b97b548e7234fd3c47168aedc0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="fast-anything-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="fast-anything-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/fast-anything" "${pkgdir}/usr/bin/fast-anything"
  install -Dm644 "${_dir}"/LICENSE-{MIT,APACHE} -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
