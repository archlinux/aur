# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=devvm-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="One development VM for every project"
arch=('x86_64' 'aarch64')
url="https://github.com/devvmhq/devvm"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/devvm-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/devvm-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('f97497a089ffae9a19a1e8e3a5c25292fa46d45f3cdef14b03638f3cdcb389f2')
sha256sums_aarch64=('add79f76485f990f5a03060dde8c41357aa148a7dd346170555d62da14dc6d88')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="devvm-${pkgver}-linux-amd64" ;;
    aarch64) _dir="devvm-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/devvm" "${pkgdir}/usr/bin/devvm"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
