# Maintainer: agony <27015 at riseup dot net>

pkgname=opencrabs-bin
pkgver=0.6.2
pkgrel=3
pkgdesc='Autonomous, self-improving AI agent in a single Rust binary (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/opencrabs/opencrabs'
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc' 'libgomp' 'libstdc++' 'openssl-3')
optdepends=('rtk: filter shell command output to save tokens')
provides=("opencrabs=${pkgver}")
conflicts=('opencrabs')
install=opencrabs.install
_release="${url}/releases/download/v${pkgver}"
source=("opencrabs-${pkgver}-LICENSE.md::https://raw.githubusercontent.com/opencrabs/opencrabs/v${pkgver}/LICENSE.md")
source_x86_64=("${_release}/opencrabs-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${_release}/opencrabs-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('f996b971825089bcd77a5dedda20ecfe7f0bd44f73238caa8467a21c1ed4e44c')
sha256sums_x86_64=('5ab49620fd8ff6cabbed0b6d1eb866e6642482c5e1b2b6368934c271c7c43a60')
sha256sums_aarch64=('346644cb7b39f5ef4426134e40be04eec14ac341736a1e7646a25bbf5f686ea2')

_home_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  mkdir -p "${HOME}"
}

build() {
  _home_env
  for shell in bash fish zsh; do
    ./opencrabs completions "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 opencrabs -t "${pkgdir}/usr/bin"
  install -Dm644 opencrabs.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 opencrabs.png -t "${pkgdir}/usr/share/pixmaps"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/opencrabs"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/opencrabs.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_opencrabs"
  install -Dm644 "opencrabs-${pkgver}-LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
