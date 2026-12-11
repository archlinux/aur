# Maintainer: agony <27015 at riseup dot net>

pkgname=fleet-cli-bin
pkgver=0.17.1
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
sha256sums_x86_64=('a54218f2cceb1f0e4a8b3f4bb98773c80cccf19cdeabc16b6a1d65ba08b12d68')
sha256sums_aarch64=('e1e3f5fdd35a0e6a192163cae1a714248ab93d6d0a156205fe22ca43f56b0902')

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
