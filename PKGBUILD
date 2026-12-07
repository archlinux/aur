# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=re_gent-bin
_pkgname=re_gent
pkgver=1.1.0
pkgrel=1
pkgdesc="Version control for AI coding agents that records and blames what an agent changed"
arch=('x86_64' 'aarch64')
url="https://github.com/regent-vcs/re_gent"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/regent-vcs/re_gent/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/re_gent_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/re_gent_${pkgver}_linux_arm64.tar.gz")
sha256sums=('e1b1427893b0c1d8b127397830e77988c4f0127e18e8048b03ac89129f27597a')
sha256sums_x86_64=('88a44730756db0055617dacdce47922e06aadfb768d599868938eb6b6df0b254')
sha256sums_aarch64=('2dd718d85dc7934824f3a5496e259cb84a0fb53a66def28ecd507728ae658def')

package() {
  install -Dm755 rgt -t "${pkgdir}/usr/bin"
  install -Dm644 completions/rgt.bash "${pkgdir}/usr/share/bash-completion/completions/rgt"
  install -Dm644 completions/_rgt -t "${pkgdir}/usr/share/zsh/site-functions"
  install -Dm644 completions/rgt.fish -t "${pkgdir}/usr/share/fish/vendor_completions.d"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
