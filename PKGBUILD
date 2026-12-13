# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-code-statusline-pro-bin
pkgver=4.1.2
pkgrel=1
pkgdesc="Feature-rich statusline for Claude Code"
arch=('x86_64' 'aarch64')
url="https://github.com/Wangnov/claude-code-statusline-pro"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/claude-code-statusline-pro-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/claude-code-statusline-pro-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('b238bfde6993c3f6b974832b3e7028771e2032eddbb39f0b269f99af84a0096d')
sha256sums_aarch64=('8b6559db49d5fdd71b1b44433399833c54ca2c6d945ee511da106074a655804d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="claude-code-statusline-pro-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="claude-code-statusline-pro-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/claude-code-statusline-pro" "${pkgdir}/usr/bin/claude-code-statusline-pro"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
