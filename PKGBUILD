# Maintainer: agony <27015 at riseup dot net>

pkgname=noca-bin
pkgver=0.0.2
pkgrel=1
pkgdesc='Run computer-use AI agents in sandboxes against desktops, browsers and terminals (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/NVIDIA/NOCA'
license=('Apache-2.0')
optdepends=('aws-cli-v2: download controller packages from S3'
            'canonical-multipass: create virtual machines'
            'cosign: verify the signature of the agent image'
            'docker: run agent sandboxes'
            'github-cli: authenticate downloads of controller packages'
            'lsof: find the running model router'
            'openssh: relay MCP servers to sandboxes'
            'org.freedesktop.secrets: store credentials in a keyring'
            'xdg-utils: open MCP login pages in a browser')
provides=("noca=${pkgver}")
conflicts=('noca')
_release="${url}/releases/download/v${pkgver}"
_raw="https://raw.githubusercontent.com/NVIDIA/NOCA/v${pkgver}"
source=("noca-${pkgver}-README.md::${_raw}/README.md"
        "noca-${pkgver}-cli.md::${_raw}/docs/cli/README.md")
source_x86_64=("${_release}/noca_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${_release}/noca_${pkgver}_linux_arm64.tar.gz")
sha256sums=('54de50b2ac6f99d74ea81736ddf4ea29ec033ec0270bfee628dd0b7198f1400d'
            '5a57572b8523864160b0d7f6ef96057f49598d7929db8c098f355b019080663c')
sha256sums_x86_64=('593e9d3dfa4c9d3c1f976e3b3a9a36d9a1ef6e3cfcab230bf9c1de643f5cbe1a')
sha256sums_aarch64=('d507606cff7dffd4f946d352367e3601ecb70ae1fca7e0a510a566c887e0f83d')

build() {
  for shell in bash fish zsh; do
    ./noca completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 noca -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/noca"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/noca.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_noca"
  install -Dm644 "noca-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "noca-${pkgver}-cli.md" "${pkgdir}/usr/share/doc/${pkgname}/cli.md"
  install -Dm644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
