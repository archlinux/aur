# Maintainer: agony <27015 at riseup dot net>

pkgname=fleet-cli-bin
pkgver=0.17.0
pkgrel=1
pkgdesc='Deploy workloads from Git to large fleets of Kubernetes clusters (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/rancher/fleet'
license=('Apache-2.0')
provides=("fleet-cli=${pkgver}")
conflicts=('fleet-cli' 'fleet' 'fleet-rust-git')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("fleet-${pkgver}-linux-amd64::${_release}/fleet-linux-amd64")
source_aarch64=("fleet-${pkgver}-linux-arm64::${_release}/fleet-linux-arm64")
sha256sums_x86_64=('8796b459aa8940bd69a942e70def8b3d4cfafa1b978ce75e3a93c37e419e93a1')
sha256sums_aarch64=('4607272456d9e4ab86478f42e63aa1db045cac9ed4a7f0f0144b2762721267f2')

build() {
  install -m755 fleet-"${pkgver}"-linux-* fleet
  for shell in bash fish zsh; do
    ./fleet completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 fleet -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/fleet"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/fleet.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_fleet"
}
