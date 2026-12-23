# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=enola-code-graph-bin
_upstream=enola
pkgver=0.5.10
pkgrel=1
pkgdesc="Code graph and architecture check with an MCP server for coding agents"
arch=('x86_64' 'aarch64')
url="https://enola.tech"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
# The unrelated AUR "enola" packages (a social-media username hunter) install the
# same /usr/bin/enola, so pacman could never co-install them anyway.
conflicts=("${_upstream}" "${_upstream}-bin")
# Upstream ships the binary already stripped, so the default strip only rewrites the
# ELF container and breaks byte-identity with the release's own .sha256 file.
options=('!strip' '!debug')

_url="https://github.com/enola-labs/${_upstream}/releases/download/v${pkgver}"

source_x86_64=("${_url}/${_upstream}-${pkgver}-linux-amd64.tar.gz")
sha256sums_x86_64=('cf16968488bfd88e857d3b21adae0361d4fbdb1e2d639ab34cb0570ebef4a476')
sha256sums_aarch64=('6c17ebedfc4f81521adde1d72433a9ccad20f00fc44169f959e7f99a2f8b0cf9')

source_aarch64=("${_url}/${_upstream}-${pkgver}-linux-arm64.tar.gz")

latestver() {
  curl -fsSL "https://api.github.com/repos/enola-labs/${_upstream}/releases/latest" |
    sed -nE 's/^ *"tag_name": *"v?([0-9][^"]*)".*/\1/p'
}

package() {
  local _uparch
  case "${CARCH}" in
    x86_64) _uparch=amd64 ;;
    aarch64) _uparch=arm64 ;;
  esac

  install -Dm755 "${_upstream}-${pkgver}-linux-${_uparch}" "${pkgdir}/usr/bin/${_upstream}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
