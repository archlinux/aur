# Maintainer: agony <27015 at riseup dot net>

pkgname=yutu-bin
pkgver=0.11.2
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
sha256sums_x86_64=('489af3fc72b9b8128c9229faf6846a282a65e3e2b2883e0882c997288ab41377')
sha256sums_aarch64=('f17fa918bb1f3a0d76d18eb88fb77bcdc3ed05b870c4b19f9820c86116228d0e')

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
