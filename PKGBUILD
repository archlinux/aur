# Maintainer: robertfoster

pkgname=kitab-bin
_pkgname=kitab
pkgver=1.70.2 # renovate: datasource=github-releases depName=t21dev/kitab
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
sha256sums_x86_64=('c777ee3c0077a1975edb06226ca01a5557edb709736f3baa4ba70ef111748d98')
sha256sums_aarch64=('85f647ba9b8bdc6c23590b0f47c8c1af5fcef408f44f22ad75bd3b28597ed111')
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
