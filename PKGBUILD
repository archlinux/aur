# Maintainer: agony <27015 at riseup dot net>

pkgname=kubecm-bin
pkgver=0.36.2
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
sha256sums_x86_64=('dc990492a3334a896d2e00c43b2138fdb01ab00a90ce04714735833bfe8a6f92')
sha256sums_aarch64=('ce871090539f1bb0f4a2ee7c23d438c7e79b02eb614adb93bc5b305d39e19535')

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
