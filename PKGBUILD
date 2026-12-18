# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_basename="agentic-toolkit-installer"
pkgname="matlab-${_basename}"
pkgver=0.5.0
pkgrel=1
pkgdesc="A unified installer for the MATLAB MCP Server, MATLAB Agentic Toolkit and Simulink Agentic Toolkit"
arch=(
  'x86_64' # x64
)
url="https://github.com/matlab/${_basename}"
license=(
  'custom'
)
depends=(
  'matlab-release>=R2021a'
)
_pkgsrc="${pkgname}-${pkgver}"
source=(
  "${_pkgsrc}-README.md::${url}/raw/refs/tags/v${pkgver}/README.md"
  "${_pkgsrc}-LICENSE.md::${url}/raw/refs/tags/v${pkgver}/LICENSE.md"
)
source_x86_64=(
  "${_pkgsrc}-x86_64::${url}/releases/download/v${pkgver}/${_basename}-linux-x64"
)
sha256sums=('fd2dba9ce53aca28e663ce82c0ce52df62b71ec9996a275ed28d4d8b3734d32c'
            '2eb513144e31cccd8a8130086d306cefeeb8cd8764246fb81b254a14ac337e99')
sha256sums_x86_64=('0e20bc9647219c70bb6a690b89094ad19fc7e5040595bb1082e1483ef677ad69')

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgsrc}-${CARCH}"   "${pkgdir}/usr/bin/${pkgname}"
  install -vDm644 "${_pkgsrc}-README.md"  "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
