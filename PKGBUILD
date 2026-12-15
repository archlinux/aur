# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mirava-cli-bin
pkgver=0.3.3
pkgrel=1
pkgdesc="Check status, package availability and speed of Iranian package mirrors, and set them for pacman, apt, npm, PyPI and more"
arch=('x86_64' 'aarch64')
url="https://github.com/MiravaOrg/mirava-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}" 'mirava')
conflicts=("${pkgname%-bin}" 'mirava')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/MiravaOrg/mirava-cli/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mirava-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mirava-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('ce16a2861bec2cb8a19a2adf20fe13a740efe37bff11d9ff1d69146de772144d')
sha256sums_aarch64=('63535591aff096e3144bbb984eb940de0a3fa3dc62d5a364546d5339867b2089')

package() {
  install -Dm755 "mirava" "${pkgdir}/usr/bin/mirava"
  ./mirava completion bash | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/mirava"
  ./mirava completion zsh | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_mirava"
  ./mirava completion fish | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/mirava.fish"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
