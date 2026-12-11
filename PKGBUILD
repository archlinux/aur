# Maintainer: robertfoster

pkgname=sonda-bin
_pkgname=sonda
_appid=io.github.m0rf30.sonda
# renovate: datasource=github-releases depName=M0Rf30/sonda
pkgver=0.3.0
pkgrel=1
pkgdesc="Debugger, disassembler and decompiler for native binaries (binary release)"
arch=(x86_64 aarch64)
url="https://github.com/M0Rf30/sonda"
license=('MIT OR Apache-2.0')
depends=(
  fontconfig
  glibc
  hicolor-icon-theme
  libgcc
  libstdc++
  libxcb
  libxkbcommon
  libxkbcommon-x11
  vulkan-icd-loader
  wayland
  zlib
)
optdepends=(
  'kuna-bin: decompiled pseudocode'
  'gcc: matching decompilation (Match tab)'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=(!strip !debug)
source_x86_64=("${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('129e2de9e4f547a16a2baddd86a5c67271b79877fbf9c50f9c97fab5afd0ff75')
sha256sums_aarch64=('5120067e922a376be1767c56d5ccc80b76dab2d6f1e7285b66d6e961e15956c2')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-unknown-linux-gnu"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "data/${_appid}.desktop" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"
  install -Dm644 "data/${_appid}.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml"
  install -Dm644 "data/icons/hicolor/scalable/apps/${_appid}.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_appid}.svg"
  # sample binary used by the in-app guided tour
  install -Dm755 -t "${pkgdir}/usr/share/${_pkgname}/sample" \
    sample/licchk sample/licchk.stripped
  install -Dm644 -t "${pkgdir}/usr/share/${_pkgname}/sample" sample/licchk.c
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
