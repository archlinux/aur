# Maintainer: agony <27015 at riseup dot net>

pkgname=kubecm-bin
pkgver=0.36.5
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
sha256sums_x86_64=('083d0d4a74170d85ea8c7430dffd3cc8ec061f005367173d4d4ea8d5948e0a7d')
sha256sums_aarch64=('d957ed2459376853cb5b5215d1bad9d7cffd2e318205231430f45e3f8eddc65c')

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
