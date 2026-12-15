# Maintainer: Mikkel Larsen <mikkeloscar@gmail.com>

pkgname=nebius-cli-bin
pkgver=0.12.320
pkgrel=1
pkgdesc='Command-line interface for Nebius Cloud (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://nebius.ai'
license=('custom')
provides=('nebius-cli')
conflicts=('nebius-cli')
options=('!strip')

_url="https://storage.eu-north1.nebius.cloud/cli/release/${pkgver}/linux"
source_x86_64=("nebius-${pkgver}-x86_64::${_url}/x86_64/nebius")
source_aarch64=("nebius-${pkgver}-aarch64::${_url}/arm64/nebius")
sha256sums_x86_64=('c7d0fe6afdeeac2ec01b69b331f04fc01d59a9005703b11b9f410030679b0a3e')
sha256sums_aarch64=('e8f5472e03162c2921a12c656395eb4215461ab184d2634c9a4ca111529a8e0b')

package() {
  local binary="${srcdir}/nebius-${pkgver}-${CARCH}"

  chmod 755 "${binary}"
  install -Dm755 "${binary}" "${pkgdir}/usr/bin/nebius"

  install -d "${pkgdir}/usr/share/bash-completion/completions"
  "${binary}" completion bash > "${pkgdir}/usr/share/bash-completion/completions/nebius"

  install -d "${pkgdir}/usr/share/zsh/site-functions"
  "${binary}" completion zsh > "${pkgdir}/usr/share/zsh/site-functions/_nebius"
}
