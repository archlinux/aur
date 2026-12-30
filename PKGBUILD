# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cronn-bin
pkgver=1.19.1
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
sha256sums_x86_64=('9dfca68a38da795fc5ae3ba40104864478fee0e95e2b24d86e4a52c800982fe8')
sha256sums_aarch64=('7fc5c7b83ad092bfada2aac5bf322a1a59da8e1c17fe1ff6fe6b021d48c6a36b')

package() {
  install -Dm755 "cronn" "${pkgdir}/usr/bin/cronn"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "completions/cronn.bash" "${pkgdir}/usr/share/bash-completion/completions/cronn"
  install -Dm644 "completions/cronn.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/cronn.fish"
  install -Dm644 "completions/cronn.zsh" "${pkgdir}/usr/share/zsh/site-functions/_cronn"
}
