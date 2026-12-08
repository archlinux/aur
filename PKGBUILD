# Maintainer: Mikkel Larsen <mikkeloscar@gmail.com>

pkgname=nebius-cli-bin
pkgver=0.12.316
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
sha256sums_x86_64=('47785e296f8451bd12fb7ad9bea92734bc2c93df85fa201a0d3406f33f778867')
sha256sums_aarch64=('467e770a81e5a414791f14f49968dcbe6476fc217e7c01c960e518c635fa8334')

package() {
  local binary="${srcdir}/nebius-${pkgver}-${CARCH}"

  chmod 755 "${binary}"
  install -Dm755 "${binary}" "${pkgdir}/usr/bin/nebius"

  install -d "${pkgdir}/usr/share/bash-completion/completions"
  "${binary}" completion bash > "${pkgdir}/usr/share/bash-completion/completions/nebius"

  install -d "${pkgdir}/usr/share/zsh/site-functions"
  "${binary}" completion zsh > "${pkgdir}/usr/share/zsh/site-functions/_nebius"
}
