# Maintainer: gilcu3
# Previous Maintainer: Frank Bearoff fbearoff at gmail dot com
# Contributor: Frank Bearoff fbearoff at gmail dot com

pkgname=dufs-bin
pkgver=0.48.0
pkgrel=1
pkgdesc='Dufs is a distinctive utility file server that supports static serving, uploading, searching, accessing control, webdav...'
arch=('x86_64' 'aarch64')
url="https://github.com/sigoden/${pkgname%-bin}"
provides=('dufs')
conflicts=('dufs')
license=('APACHE' 'MIT')
source_x86_64=("${url}/releases/download/v${pkgver}/${pkgname%-bin}-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${pkgname%-bin}-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
source=("https://raw.githubusercontent.com/sigoden/dufs/main/LICENSE-MIT")
sha256sums=('4623d04ec401ec83c94b935d75d8b4329e860580e91ed777ef03a0aa3b31bb04')
sha256sums_x86_64=('a767f6fe118d61e73cffdf32108d9a9688d4f3286ed215c4e32ed4ceb71b20be')
sha256sums_aarch64=('582e522d84c0570b4f61b5eeeab6cbc85cedc08929c8209329db0bfc39aa59c8')
package() {
  install -Dm755 "dufs" "${pkgdir}/usr/bin/${pkgname%-bin}"
  install -Dm644 "LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname%-bin}/LICENSE"
}
