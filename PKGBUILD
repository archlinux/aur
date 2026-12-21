# Maintainer: robertfoster

pkgname=emporio-bin
_pkgname=emporio
_appid=io.github.m0rf30.emporio
# renovate: datasource=github-releases depName=M0Rf30/emporio
pkgver=0.11.1
pkgrel=1
pkgdesc="A Flatpak app store: Flathub browsing, updates, permission overrides and repository management (binary release)"
arch=(x86_64 aarch64)
url="https://github.com/M0Rf30/emporio"
license=('MIT OR Apache-2.0')
depends=(
  flatpak
  fontconfig
  glibc
  hicolor-icon-theme
  libgcc
  libxcb
  libxkbcommon
  libxkbcommon-x11
  vulkan-icd-loader
  wayland
  xdg-desktop-portal
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=(!strip !debug)
source_x86_64=("${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b628e4dda242db5542d86d3d8d840d99026e72bcc1db171f651b0ebc94df7674')
sha256sums_aarch64=('fac2b63f8a1cfa4185c8bb97d8b7201c3bc6ba8b1bc244c073b71e7300b1e3ce')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-unknown-linux-gnu"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "data/${_appid}.desktop" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"
  install -Dm644 "data/${_appid}.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml"
  install -Dm644 "data/icons/hicolor/scalable/apps/${_appid}.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_appid}.svg"
  install -Dm644 "data/${_appid}.search-provider.ini" \
    "${pkgdir}/usr/share/gnome-shell/search-providers/${_appid}.search-provider.ini"
  install -Dm644 "data/${_appid}.service" \
    "${pkgdir}/usr/share/dbus-1/services/${_appid}.service"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
