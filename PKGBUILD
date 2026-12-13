# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cliproxy-rs-bin
pkgver=0.4.7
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
sha256sums_x86_64=('a4b0bba1b3bfe45fd625b126c11231e07e797d33ac301ba1bad4b71549418743')
sha256sums_aarch64=('7c816e8930c02574f8fbc03e139b4ac8d7ce44b1e0d2ce60d830a6f086159cdc')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cliproxy-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cliproxy-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cliproxy" "${pkgdir}/usr/bin/cliproxy"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
