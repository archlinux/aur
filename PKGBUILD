# Maintainer: agony <27015 at riseup dot net>

pkgname=kubernetes-mcp-server-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Model Context Protocol (MCP) server for Kubernetes and OpenShift (prebuilt)'
arch=('x86_64' 'aarch64' 'powerpc64le')
url='https://github.com/containers/kubernetes-mcp-server'
license=('Apache-2.0')
depends=('glibc')
provides=("kubernetes-mcp-server=${pkgver}")
conflicts=('kubernetes-mcp-server')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("kubernetes-mcp-server-${pkgver}-linux-amd64::${_release}/kubernetes-mcp-server-linux-amd64")
source_aarch64=("kubernetes-mcp-server-${pkgver}-linux-arm64::${_release}/kubernetes-mcp-server-linux-arm64")
source_powerpc64le=("kubernetes-mcp-server-${pkgver}-linux-ppc64le::${_release}/kubernetes-mcp-server-linux-ppc64le")
sha256sums_x86_64=('cac9b4475bc94d2ba40041b9c1fc828459ad8bbc77c8b1d3804f4ed6a3ef2e61')
sha256sums_aarch64=('72b1c54c4781d291451daac7bde86b1aa3a1a6754563f4e0531e875c593f3705')
sha256sums_powerpc64le=('23e94e9aca481ea1c00642efdf9c85e29e323040b3adffa95f2eef12df603f8c')

build() {
  install -m755 kubernetes-mcp-server-"${pkgver}"-linux-* kubernetes-mcp-server
  for shell in bash fish zsh; do
    ./kubernetes-mcp-server completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 kubernetes-mcp-server -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/kubernetes-mcp-server"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/kubernetes-mcp-server.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_kubernetes-mcp-server"
}
