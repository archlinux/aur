# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hcom-bin
pkgver=0.7.32
pkgrel=1
pkgdesc="Let AI agents message, watch and spawn each other across terminals"
arch=('x86_64' 'aarch64')
url="https://github.com/aannoo/hcom"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/hcom-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/hcom-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('18991a9ed9cedf6a21c6f452f25819220f4569c7c4ff93d75fcfbfb9b907edef')
sha256sums_aarch64=('1c74d18ec40a64896b50459eaf58223867aa15edf8927f63712ffcbc49b366df')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="hcom-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="hcom-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/hcom" "${pkgdir}/usr/bin/hcom"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
