# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=elevenlabs-cli-bin
pkgver=1.20.0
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
sha256sums_x86_64=('2d67495a512639ce037443762abe00f97ad375b794254a3b7eb9e98b38b8924f')
sha256sums_aarch64=('8b9b2f247fd97f246861609da46dd753d18130658cb3fbcc58ef2d91753f7242')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="elevenlabs-cli-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="elevenlabs-cli-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/elevenlabs" "${pkgdir}/usr/bin/elevenlabs"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
