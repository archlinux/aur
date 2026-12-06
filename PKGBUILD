# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cliproxy-rs-bin
pkgver=0.4.6
pkgrel=1
pkgdesc="Local endpoint to use DeepSeek, GLM, Kimi and OpenRouter models in Codex CLI and Claude Code"
arch=('x86_64' 'aarch64')
url="https://github.com/vayungodara/cliproxy-rs"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cliproxy-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cliproxy-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5cb29d3599902f6a2792b341866f30b884aeb3ec2fb89b5db80c67b8b0767aa1')
sha256sums_aarch64=('93b52c7e6697049a95c4be6e2bad89736129b4bfe79c02930116b24dc780e029')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cliproxy-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cliproxy-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cliproxy" "${pkgdir}/usr/bin/cliproxy"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
