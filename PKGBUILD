# Maintainer: robertfoster

pkgname=njmule-bin
_pkgname=njmule
# renovate: datasource=github-releases depName=njMule/njMule
pkgver=0.10.0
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
sha256sums_x86_64=('21f85b48e18472e59c4fed6dfcb5ac000e9eaf79dccef1d1e8968f1b6e6b8711')
sha256sums_aarch64=('40f9aa6235182dc5d266cc771f2f6c1c48753492320efec07c9f5728552b2b64')
noextract=("${_pkgname}_${pkgver}_amd64.deb" "${_pkgname}_${pkgver}_arm64.deb")

package() {
  local _deb
  for _deb in "${srcdir}"/*.deb; do
    bsdtar -xOf "${_deb}" 'data.tar*' | bsdtar -xpf - -C "${pkgdir}"
  done
  chmod 755 "${pkgdir}"
}
