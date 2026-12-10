# Maintainer: Mikkel Larsen <mikkeloscar@gmail.com>

pkgname=nebius-cli-bin
pkgver=0.12.318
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
sha256sums_x86_64=('d580ef2e62d7939589aa7fa0a2f25206c22e96b5e8c1d308db723190cd28a7b4')
sha256sums_aarch64=('eeaf3d55c86340028c07ee6be3bb8f97a49b0bc90003fc7e053d1b1e58f093b0')

package() {
  local binary="${srcdir}/nebius-${pkgver}-${CARCH}"

  chmod 755 "${binary}"
  install -Dm755 "${binary}" "${pkgdir}/usr/bin/nebius"

  install -d "${pkgdir}/usr/share/bash-completion/completions"
  "${binary}" completion bash > "${pkgdir}/usr/share/bash-completion/completions/nebius"

  install -d "${pkgdir}/usr/share/zsh/site-functions"
  "${binary}" completion zsh > "${pkgdir}/usr/share/zsh/site-functions/_nebius"
}
