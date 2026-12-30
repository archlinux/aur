# Maintainer: agony <27015 at riseup dot net>

pkgname=kubecm-bin
pkgver=0.36.3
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
sha256sums_x86_64=('7b118909f241d154e9a42b3e6c8af13eda966c4182b66fdf0a5b6fadf8f385b4')
sha256sums_aarch64=('5da08a02f1ac56a49caa58fb6ab8f5a493c22fd82c6a49ffddd13ae95a680088')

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
