# Maintainer: Joy Jasper <0x73757375@gmail.com>

pkgname=zword-bin
_pkgname=zword
pkgver=0.2.4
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
  'fc0be176b38b44ad92f2dbb2c28f6dd021b75d61ebed87bec10da95458811e1c'
)
sha256sums_aarch64=(
  '73d9cfb1f8e43dd7cb5b670102c50aa26209a4f20406b695c98caf1044e86610'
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
