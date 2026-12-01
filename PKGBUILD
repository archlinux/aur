# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-code-rust-bin
pkgver=0.16.4
pkgrel=1
pkgdesc="A native terminal interface for Claude Code that renders inline into the terminal's scrollback"
arch=('x86_64' 'aarch64')
url="https://github.com/srothgan/claude-code-rust"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug' '!emptydirs')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/claude-code-rust-${pkgver}-linux-x64-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/claude-code-rust-${pkgver}-linux-arm64-gnu.tar.gz")
sha256sums_x86_64=('7b1099b6d28a8db5b3addefc2ec989c9c56e59b98de88eebbaeacac1f386f530')
sha256sums_aarch64=('952c56fbda1d45ace55149ceade639dd2d259e7c031417ab74a8cf40c21c4213')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="claude-code-rust-${pkgver}-linux-x64-gnu" ;;
    aarch64) _dir="claude-code-rust-${pkgver}-linux-arm64-gnu" ;;
  esac
  cd "$_dir"
  install -d "${pkgdir}/opt/${pkgname}" "${pkgdir}/usr/bin"
  cp -a . "${pkgdir}/opt/${pkgname}/"
  ln -s "/opt/${pkgname}/claude-rs" "${pkgdir}/usr/bin/claude-rs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
