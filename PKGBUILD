# Maintainer: Olivier Michaelis <https://github.com/oliviermichaelis/aur-packages>

pkgname=spacectl-bin
pkgver=1.30.0 # renovate: datasource=github-releases depName=spacelift-io/spacectl
pkgrel=1
pkgdesc="Spacelift client and CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/spacelift-io/spacectl"
license=('MIT')
provides=("spacectl=${pkgver}")
conflicts=('spacectl')
options=('!strip' '!debug')

source_x86_64=("spacectl-${pkgver}-x86_64.zip::https://github.com/spacelift-io/spacectl/releases/download/v${pkgver}/spacectl_${pkgver}_linux_amd64.zip")
source_aarch64=("spacectl-${pkgver}-aarch64.zip::https://github.com/spacelift-io/spacectl/releases/download/v${pkgver}/spacectl_${pkgver}_linux_arm64.zip")

sha256sums_x86_64=('f7ea11044bdaf06ec9c760003e002aad2635749bf1f488f6204dc3d83d3aaf82')
sha256sums_aarch64=('cd477088c4ad257f290351f081f4eebd8baa8c577cdd540e8ab874221aa802bc')

package() {
  install -Dm755 spacectl -t "${pkgdir}/usr/bin/"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -Dm644 completions/spacectl.bash "${pkgdir}/usr/share/bash-completion/completions/spacectl"
  install -Dm644 completions/spacectl.zsh "${pkgdir}/usr/share/zsh/site-functions/_spacectl"
  install -Dm644 completions/spacectl.fish -t "${pkgdir}/usr/share/fish/vendor_completions.d/"
}
