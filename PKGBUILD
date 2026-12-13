# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cc-pane-bin
pkgver=0.13.9
pkgrel=1
pkgdesc="Web version of CC-Panes, a multi-instance split-pane manager for Claude Code"
arch=('x86_64' 'aarch64')
url="https://github.com/wuxiran/cc-pane"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/wuxiran/cc-pane/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cc-panes-web_${pkgver}_linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cc-panes-web_${pkgver}_linux-aarch64.tar.gz")
sha256sums=('4e2b851b4f15c6ae5e92074b5019d25a4df77458dec9eed43747c052fc4bd385')
sha256sums_x86_64=('3355c847d50acc2869806fe8821ec51c8ecce6a8e9aff224e7eca86b82fb475f')
sha256sums_aarch64=('87d5285045220682065d5f90fc0263be887f460d26a1b7de2d20077801d1a0c3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cc-panes-web_${pkgver}_linux-x86_64" ;;
    aarch64) _dir="cc-panes-web_${pkgver}_linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/cc-panes-web" "${pkgdir}/usr/bin/cc-panes-web"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
