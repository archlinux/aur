# Maintainer: robertfoster

pkgname=njmule-bin
_pkgname=njmule
# renovate: datasource=github-releases depName=njMule/njMule
pkgver=0.5.3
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
sha256sums_x86_64=('7e0084bf63cd3646cdc0bdd200cbe3f29b5232c56b4b22a8519fda7a6a7e34d2')
sha256sums_aarch64=('8d92887139091d05ef803836f1239d14ce14cc92474e6f2c7241ee350b52d511')
noextract=("${_pkgname}_${pkgver}_amd64.deb" "${_pkgname}_${pkgver}_arm64.deb")

package() {
  local _deb
  for _deb in "${srcdir}"/*.deb; do
    bsdtar -xOf "${_deb}" 'data.tar*' | bsdtar -xpf - -C "${pkgdir}"
  done
  chmod 755 "${pkgdir}"
}
