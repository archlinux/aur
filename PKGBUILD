# Maintainer: robertfoster

pkgname=kitab-bin
_pkgname=kitab
pkgver=1.71.0 # renovate: datasource=github-releases depName=t21dev/kitab
pkgrel=1
pkgdesc="Fast, native GPU-drawn reader for PDF, ebooks, comics, DjVu and Markdown (binary release)"
arch=(x86_64 aarch64)
url="https://github.com/t21dev/kitab"
license=(AGPL-3.0-or-later)
depends=(
  glibc
  hicolor-icon-theme
  libgcc
  libxcb
  libxkbcommon
  libxkbcommon-x11
  vulkan-icd-loader
  wayland
)
optdepends=('speech-dispatcher: read documents aloud')
provides=(kitab)
conflicts=(kitab)
options=(!strip !debug)
source_x86_64=("${_pkgname}-${pkgver}-amd64.deb::${url}/releases/download/v${pkgver}/Kitab_${pkgver}_amd64.deb")
source_aarch64=("${_pkgname}-${pkgver}-arm64.deb::${url}/releases/download/v${pkgver}/Kitab_${pkgver}_arm64.deb")
sha256sums_x86_64=('ace32c731ea9c92db167aa1583c8e29044b37ac4cb2607e16721652939d5e3a4')
sha256sums_aarch64=('fc7f78d3d4ac306ade9145a74fe752aa75516205ee67a1e426bd45a610ca4169')
noextract=("${_pkgname}-${pkgver}-amd64.deb" "${_pkgname}-${pkgver}-arm64.deb")

package() {
  local _deb
  for _deb in "${srcdir}"/*.deb; do
    bsdtar -xOf "${_deb}" 'data.tar*' | bsdtar -xpf - -C "${pkgdir}"
  done
  chmod 755 "${pkgdir}"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
    "${pkgdir}/usr/share/doc/${_pkgname}/copyright" \
    "${pkgdir}/usr/share/doc/${_pkgname}/NOTICE"
  rm -r "${pkgdir}/usr/share/doc"
}
