# Maintainer: robertfoster

pkgname=pitorrent-bin
_pkgname=piTorrent
pkgver=0.4.0 # renovate: datasource=github-releases depName=rtyt3000/piTorrent
pkgrel=1
pkgdesc="Desktop BitTorrent client in Rust (iced + librqbit) with JS search plugins (binary release)"
arch=(x86_64)
url="https://github.com/rtyt3000/piTorrent"
license=(MIT Apache-2.0)
depends=(
  gcc-libs
  gdk-pixbuf2
  glib2
  glibc
  gtk3
  libx11
  libxcursor
  libxkbcommon
  libxkbcommon-x11
  openssl
  wayland
)
optdepends=(
  'vulkan-icd-loader: GPU accelerated rendering'
  'libglvnd: OpenGL/EGL rendering fallback'
)
provides=(pitorrent)
conflicts=(pitorrent)
options=(!strip !debug)
source=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('8d5f86b927efa79d70dde4d58927f8043bbea0e463eb7181fc6e2441a77cf4fb')

package() {
  cd "${_pkgname}-${pkgver}-linux-x86_64"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/pitorrent"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-icons.txt"
  install -Dm644 LICENSE-Apache-2.0.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-Apache-2.0.txt"
}
