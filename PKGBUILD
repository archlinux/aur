# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=enola-code-graph-bin
_upstream=enola
pkgver=0.5.9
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
sha256sums_x86_64=('566305f2baf9ffdf64d9987aa33049df0b8ce615deb475d0506a21bdca219fcf')

source_aarch64=("${_url}/${_upstream}-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('227523919056d91ad575143ed69113b9499764f7996277c1d1a3f8a13c815756')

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
