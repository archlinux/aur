# Maintainer: John-Michael Mulesa <jmulesa@gmail.com>
# Contributor: David Birks <david@birks.dev>

pkgname=gascity-bin
pkgver=1.6.2
pkgrel=1
pkgdesc='Orchestration-builder SDK for multi-agent coding workflows'
arch=('x86_64' 'aarch64')
url='https://github.com/gastownhall/gascity'
license=('MIT')
depends=(
  'git'
  'jq'
  'lsof'
  'dolt'
  'beads'
  'procps-ng'
  'tmux'
)
optdepends=(
  'github-cli: GitHub gate checks'
  'util-linux: flock for the default work-tracking backend'
)
provides=("gascity=${pkgver}")
conflicts=('gascity' 'graphviz')
options=('!strip' '!debug')
source_x86_64=("https://github.com/gastownhall/gascity/releases/download/v${pkgver}/gascity_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("https://github.com/gastownhall/gascity/releases/download/v${pkgver}/gascity_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('56df87201ff6f85311b79d1423c2012862e943d6c7e8f437e6b214787ecd772a')
sha256sums_aarch64=('d0abe69e6ca314e6c5b9d6fb3e3662dc9ee74e3d3c9ef588d015791cbba96853')

package() {
  install -Dm755 gc gc-osc7501 gc-write-mint -t "${pkgdir}/usr/bin/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Shell completions
  install -dm755 \
    "${pkgdir}/usr/share/bash-completion/completions" \
    "${pkgdir}/usr/share/zsh/site-functions" \
    "${pkgdir}/usr/share/fish/vendor_completions.d"

  ./gc completion bash > "${pkgdir}/usr/share/bash-completion/completions/gc"
  ./gc completion zsh > "${pkgdir}/usr/share/zsh/site-functions/_gc"
  ./gc completion fish > "${pkgdir}/usr/share/fish/vendor_completions.d/gc.fish"
}
