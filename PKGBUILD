# Maintainer: George Alexiou <goten002@gmail.com>

pkgname=nsc-bin
_pkgname=nsc
pkgver=2.16.0
pkgrel=1
pkgdesc="Tool for creating NATS operator, account and user access configurations (prebuilt binary)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/nats-io/nsc"
license=('Apache-2.0')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!debug')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-amd64.zip::${_release}/nsc-linux-amd64.zip")
source_aarch64=("${_pkgname}-${pkgver}-arm64.zip::${_release}/nsc-linux-arm64.zip")
source_armv7h=("${_pkgname}-${pkgver}-armv7.zip::${_release}/nsc-linux-armv7.zip")
# From upstream SHA256SUMS-nsc.txt
sha256sums_x86_64=('cebc6a8a8d7a995114497249edf548ceb3b0b18ec4b9646203560b8c85c1ef84')
sha256sums_aarch64=('bd9496c6c0e20f305932ec0141fab6b9943907a2f1dd240b819e99df1e340d76')
sha256sums_armv7h=('b7529f78fc21bba8bd885dd6209b7cfeac585c0b1699ea8d765fcc91218eced0')

build() {
  # Completions; nsc writes a config dir on first run, so keep it out of $HOME.
  local sh
  for sh in bash zsh fish; do
    HOME="${srcdir}/home" XDG_CONFIG_HOME="${srcdir}/home/.config" XDG_DATA_HOME="${srcdir}/home/.local/share" \
      ./nsc completion "$sh" > "nsc.${sh}"
  done
}

package() {
  install -Dm755 nsc -t "${pkgdir}/usr/bin/"
  install -Dm644 nsc.bash "${pkgdir}/usr/share/bash-completion/completions/nsc"
  install -Dm644 nsc.zsh "${pkgdir}/usr/share/zsh/site-functions/_nsc"
  install -Dm644 nsc.fish "${pkgdir}/usr/share/fish/vendor_completions.d/nsc.fish"
}
