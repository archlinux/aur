# Maintainer: Joy Jasper <0x73757375@gmail.com>

pkgname=zword-bin
_pkgname=zword
pkgver=0.2.2
pkgrel=1
pkgdesc='Fast reverse engineering engine and MCP server for AI agents (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/sai2fast/zword'
license=('Apache-2.0')
depends=(
  'glibc'
  'libgcc'
)
provides=('zword')
conflicts=('zword')
options=('!strip' '!debug')
source_x86_64=(
  "https://github.com/sai2fast/zword/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
)
source_aarch64=(
  "https://github.com/sai2fast/zword/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz"
)
sha256sums_x86_64=(
  '0ed2f9f8ed54c0c5347ed2a5fd7f9d879946a15c315c165ed9fbf7ec18a7f213'
)
sha256sums_aarch64=(
  '14116a608b6daef35de2086743cc59686f2815ccade2febbcfd3d42b4ee50e53'
)

package() {
  local _src="${srcdir}/${_pkgname}-v${pkgver}-${CARCH}-unknown-linux-gnu"

  # Binaries
  install -Dm755 "${_src}/zword" "${pkgdir}/usr/bin/zword"
  install -Dm755 "${_src}/zword-mcp" "${pkgdir}/usr/bin/zword-mcp"

  # Documentation & MCP client examples
  install -Dm644 "${_src}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${_src}/CHANGELOG.md" "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
  install -Dm644 "${_src}/SECURITY.md" "${pkgdir}/usr/share/doc/${pkgname}/SECURITY.md"
  install -dm755 "${pkgdir}/usr/share/doc/${pkgname}/docs"
  cp -a "${_src}/docs/." "${pkgdir}/usr/share/doc/${pkgname}/docs/"
  install -dm755 "${pkgdir}/usr/share/doc/${pkgname}/examples/mcp"
  cp -a "${_src}/examples/mcp/." "${pkgdir}/usr/share/doc/${pkgname}/examples/mcp/"
  chmod -R u=rwX,go=rX "${pkgdir}/usr/share/doc/${pkgname}"

  # Licenses & third-party notices
  install -Dm644 "${_src}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${_src}/THIRD-PARTY-NOTICES.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.txt"
}
