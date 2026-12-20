# Maintainer: robertfoster

pkgname=kitab-bin
_pkgname=kitab
pkgver=1.50.2 # renovate: datasource=github-releases depName=t21dev/kitab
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
sha256sums_x86_64=('e8a9a6fea79428d3321d97a457e81a98de43ab3bda9ccc0210c4fb00a6332dbe')
sha256sums_aarch64=('f5dd67398601e5f5cb865ca4a1f6272d7ba122c93616818fffa6531efd7c9f60')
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
