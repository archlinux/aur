# Maintainer: agony <27015 at riseup dot net>

pkgname=kubecm-bin
pkgver=0.36.1
pkgrel=1
pkgdesc='Manage your kubeconfig more easily (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/sunny0826/kubecm'
license=('Apache-2.0')
provides=("kubecm=${pkgver}")
conflicts=('kubecm')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("${_release}/kubecm_v${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${_release}/kubecm_v${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('076a9103c0ce4f323399a850f0df07a211a6de6d9d6ca3c758762f7b2765ea0a')
sha256sums_aarch64=('d34d85728d7ecb87335bf469b3d449f6a89da91541816d1923cd871583efa38c')

build() {
  for shell in bash fish zsh; do
    ./kubecm completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 kubecm -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/kubecm"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/kubecm.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_kubecm"
}
