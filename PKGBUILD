# Maintainer: robertfoster

pkgname=njmule-bin
_pkgname=njmule
# renovate: datasource=github-releases depName=njMule/njMule
pkgver=0.6.0
pkgrel=1
pkgdesc="Modern eMule-compatible eD2K/Kad client with desktop and web UI (binary release)"
arch=(x86_64 aarch64)
url="https://github.com/njMule/njMule"
license=(GPL-3.0-or-later)
depends=(
  cairo
  dbus
  gdk-pixbuf2
  glib2
  glibc
  gtk3
  hicolor-icon-theme
  libgcc
  libsoup3
  webkit2gtk-4.1
)
provides=(njmule)
conflicts=(njmule)
options=(!strip !debug)
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_arm64.deb")
sha256sums_x86_64=('465e7dd18e9449ae279e711e08d84b86bf8ba1d6a3cd3d5e566b76a0bdaf902a')
sha256sums_aarch64=('9ce07e67ae095ae55798b81e1de6e951e8ea0644d328681629b2980f3c5c4caa')
noextract=("${_pkgname}_${pkgver}_amd64.deb" "${_pkgname}_${pkgver}_arm64.deb")

package() {
  local _deb
  for _deb in "${srcdir}"/*.deb; do
    bsdtar -xOf "${_deb}" 'data.tar*' | bsdtar -xpf - -C "${pkgdir}"
  done
  chmod 755 "${pkgdir}"
}
