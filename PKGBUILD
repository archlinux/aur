# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cliproxy-rs-bin
pkgver=0.4.8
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
sha256sums_x86_64=('4e74c6d1d04276e8b585de2e19403738e2c03a0da0743129f863e12fdc555b15')
sha256sums_aarch64=('2488bc110fdd8b9b0627cb5c675ba8a210dff79e981e89beaec5cb679a137932')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cliproxy-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cliproxy-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cliproxy" "${pkgdir}/usr/bin/cliproxy"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
