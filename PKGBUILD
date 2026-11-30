# Maintainer: agony <27015 at riseup dot net>

pkgname=yutu-bin
pkgver=0.11.1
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
sha256sums_x86_64=('dac10bafa70d9647e22e003a90b55f7cce6f0460df5e4577f88546d32d3d8459')
sha256sums_aarch64=('62430caae0e522c4df72606962ff8666b457888f5ea01ad1fc33da069eddb7bb')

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
