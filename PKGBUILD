# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pagesift-bin
pkgver=1.7.0
pkgrel=1
pkgdesc="Local-first web and document ingestion engine"
arch=('x86_64' 'aarch64')
url="https://github.com/yolow92/pagesift"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pagesift-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pagesift-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('ed6cf80ce894cbb4b27c6ebdb4da4991357d8bc0758ac555677c45eb14fe95e9')
sha256sums_aarch64=('e5fce0c691e2d7831cc7962dc638fa53a42f6f28eb0ea84267dcdbc344561487')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pagesift-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="pagesift-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/pagesift" "${pkgdir}/usr/bin/pagesift"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
