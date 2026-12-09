# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cronn-bin
pkgver=1.18.1
pkgrel=1
pkgdesc="Cron service with extras"
arch=('x86_64' 'aarch64')
url="https://github.com/umputun/cronn"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cronn_v${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cronn_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e6445d3762d7a444d16e26d674418aaf0ce5ce56ad988a1a18d247628f794e7b')
sha256sums_aarch64=('48e33f967d5d88150cd2df9cb7b13a37ca298a7f713e2f14d385944b4c304392')

package() {
  install -Dm755 "cronn" "${pkgdir}/usr/bin/cronn"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "completions/cronn.bash" "${pkgdir}/usr/share/bash-completion/completions/cronn"
  install -Dm644 "completions/cronn.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/cronn.fish"
  install -Dm644 "completions/cronn.zsh" "${pkgdir}/usr/share/zsh/site-functions/_cronn"
}
