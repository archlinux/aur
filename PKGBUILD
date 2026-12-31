# Maintainer: agony <27015 at riseup dot net>

pkgname=yutu-bin
pkgver=0.11.3
pkgrel=1
pkgdesc='CLI, MCP server, and AI agent to automate YouTube workflows (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/eat-pray-ai/yutu'
license=('Apache-2.0')
provides=("yutu=${pkgver}")
conflicts=('yutu')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("yutu-${pkgver}-linux-amd64::${_release}/yutu-linux-amd64")
source_aarch64=("yutu-${pkgver}-linux-arm64::${_release}/yutu-linux-arm64")
sha256sums_x86_64=('2e89fc48ee9a1857ea6d8bd5b495b9efb6bdc6d72d122954fe1bb520d72048af')
sha256sums_aarch64=('92cc54926c394739f043a1851bc526b3921b2b6dfc2c14355b5edeebdd3deef6')

build() {
  install -m755 yutu-"${pkgver}"-linux-* yutu
  for shell in bash fish zsh; do
    ./yutu completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 yutu -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/yutu"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/yutu.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_yutu"
}
