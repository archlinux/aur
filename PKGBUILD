# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

: "${MAKEPKG_MATLAB_PREFIX:=/opt}"
: "${MAKEPKG_MATLAB_ROOT:=${MAKEPKG_MATLAB_PREFIX}/MATLAB}"

_basename="matlab-mcp-server"
_release="R2020b"
_pkgname="${_basename/matlab/matlab-${_release,,}}"
pkgname="${_pkgname}-bin"
pkgver=0.9.0
pkgrel=1
pkgdesc="Run MATLAB® using AI applications with the official MATLAB MCP Server from MathWorks® (${_release})"
arch=(
  'x86_64' # glnxa64
)
# url="https://www.mathworks.com/products/matlab-mcp-server.html"
_url="https://github.com/matlab/${_basename}"
url="${_url}/tree/v${pkgver}"
license=(
  'BSD-3-Clause'
)
depends=(
  # "matlab-${_release,,}"
  'sh'
)
_pkgsrc="${_basename}-${pkgver}"
source=(
  "${_basename}-versioned.sh"
  "${_pkgsrc}-README.md::${_url}/raw/refs/tags/v${pkgver}/README.md"
  "${_pkgsrc}-LICENSE.md::${_url}/raw/refs/tags/v${pkgver}/LICENSE.md"
)
source_x86_64=(
  "${_pkgsrc}-x86_64::${_url}/releases/download/v${pkgver}/matlab-mcp-core-server-glnxa64"
)
sha256sums=('20330dfd2fcad8909d6d6560c3e90ef4a1e7a8706b0a33c3b2257912430e0ddf'
            '1714f05e764d1a38483f2091603b2b937190aa5a3583cb71d25e9525c535aafe'
            'ad58146f20a6c31a5147a1e0f6a726ee039c9bb3dc89a4b4752c0b7416defcb7')
sha256sums_x86_64=('46084b91e64692d30285e109cc13d13e52b35f4e879a18f2cd82c9c8048f7f2f')

prepare() {
  cd "${srcdir}"
  sed -e "s|@@MATLAB_ROOT@@|${MAKEPKG_MATLAB_ROOT}|g" \
      -e "s|@@MATLAB_RELEASE@@|${_release}|g" \
      -e "s|@@MATLAB_RELEASE_LOWERCASE@@|${_release,,}|g" \
      -i "${_basename}-versioned.sh"
}

package() {
  cd "${srcdir}"
  install -vDm755 "${_basename}-versioned.sh" "${pkgdir}/usr/bin/${_basename}-${_release}"
  install -vDm755 "${_pkgsrc}-${CARCH}"       "${pkgdir}/usr/lib/${_pkgname}/${_basename}"
  install -vDm644 "${_pkgsrc}-README.md"      "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-LICENSE.md"     "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE.md"
}