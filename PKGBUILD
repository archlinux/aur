# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aigitcommit-bin
pkgver=1.9.7
pkgrel=1
pkgdesc="Generate Conventional Commit messages using OpenAI-compatible APIs"
arch=('x86_64' 'aarch64')
url="https://github.com/mingcheng/aigitcommit"
license=('MIT')
depends=('glibc' 'libgcc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/aigitcommit-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/aigitcommit-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('90a1696829305f9fb909cd5eb7a75a3733855b218663ca206de60f1dc7fbc58a')
sha256sums_aarch64=('ab3543867dc54fdb634b7c00e3dd4086cb14e1968dd7313b3b6d8738f6ef7615')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="aigitcommit-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="aigitcommit-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/aigitcommit" "${pkgdir}/usr/bin/aigitcommit"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
