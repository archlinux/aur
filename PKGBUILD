# Maintainer: robertfoster

pkgname=flick-bin
_pkgname=flick
pkgver=0.1.4 # renovate: datasource=github-releases depName=MohtashamMurshid/flick
pkgrel=1
pkgdesc="Rust media player with a monochrome GPUI interface and libmpv playback (binary release)"
arch=(x86_64)
url="https://github.com/MohtashamMurshid/flick"
license=(MIT)
depends=(
  glibc
  hicolor-icon-theme
  libbluray
  libdvdnav
  libgcc
  libglvnd
  libx11
  libxcb
  libxkbcommon
  libxkbcommon-x11
  mpv
  vulkan-icd-loader
  wayland
)
optdepends=('ffmpeg: additional media tools')
provides=(flick)
conflicts=(flick)
options=(!strip !debug)
source=("${_pkgname}-${pkgver}-amd64.deb::${url}/releases/download/v${pkgver}/Flick-Linux-amd64.deb")
sha256sums=('3da524fb2d9f173514a97c19435fd70749443ce48172ac2ba3f11864f2a649a7')
noextract=("${_pkgname}-${pkgver}-amd64.deb")

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-amd64.deb" 'data.tar*' | bsdtar -xpf - -C "${pkgdir}"
  chmod 755 "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/share/doc/${_pkgname}/copyright" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  rm -r "${pkgdir}/usr/share/doc"
}
