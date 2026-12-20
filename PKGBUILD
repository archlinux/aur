# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cc-pane-bin
pkgver=0.13.11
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
sha256sums_x86_64=('f5f73f25e7284a68f3b83d2323eb0b693ce5efe32ed7a4a2b8a25bdd3c26df6e')
sha256sums_aarch64=('584ae7c2876c54f25a84ca136e76ed2fa8888fa60a704760a4bf58a3496be3d6')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cc-panes-web_${pkgver}_linux-x86_64" ;;
    aarch64) _dir="cc-panes-web_${pkgver}_linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/cc-panes-web" "${pkgdir}/usr/bin/cc-panes-web"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
