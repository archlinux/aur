# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=elevenlabs-cli-bin
pkgver=1.19.0
pkgrel=1
pkgdesc="Command line interface for ElevenLabs voice agents"
arch=('x86_64' 'aarch64')
url="https://github.com/elevenlabs/cli"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/elevenlabs-cli-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/elevenlabs-cli-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4440be1d4a0692f7126eb260cf3d223eb30eb31a297dbbfdea12f8e00131f7c0')
sha256sums_aarch64=('4613333b9d612a322346c200cbf8464c9bfb9430f44e4d5b4cb9a9b59ae185d5')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="elevenlabs-cli-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="elevenlabs-cli-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/elevenlabs" "${pkgdir}/usr/bin/elevenlabs"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
