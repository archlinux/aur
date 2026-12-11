# Maintainer: robertfoster

pkgname=xdg-desktop-portal-gpui-bin
_pkgname=xdg-desktop-portal-gpui
# renovate: datasource=github-releases depName=M0Rf30/xdg-desktop-portal-gpui
pkgver=0.4.0
pkgrel=1
pkgdesc='An xdg-desktop-portal backend with GPUI dialogs: app chooser, notifications, inhibit, screen capture, printing and more, without GTK or Qt (binary release)'
arch=(x86_64 aarch64)
url="https://github.com/M0Rf30/xdg-desktop-portal-gpui"
license=('MIT OR Apache-2.0')
depends=(
  fontconfig
  glibc
  libgcc
  libxcb
  libxkbcommon
  libxkbcommon-x11
  vulkan-driver
  vulkan-icd-loader
  wayland
  xdg-desktop-portal
)
optdepends=('cups: printing')
provides=("${_pkgname}" xdg-desktop-portal-impl)
conflicts=("${_pkgname}")
options=(!strip !debug)
source_x86_64=("${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('869f6a1e13b1fe01443c86983d43f5ef717e51e6de414de1ed0188f95d59b336')
sha256sums_aarch64=('1e363909d872f018b3744bb0b572f41a9a4e4961b6d2a902b49d6d23e968cf9b')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-unknown-linux-gnu"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/lib/${_pkgname}"
  install -Dm644 data/gpui.portal \
    "${pkgdir}/usr/share/xdg-desktop-portal/portals/gpui.portal"
  install -Dm644 data/org.freedesktop.impl.portal.desktop.gpui.service \
    "${pkgdir}/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.gpui.service"
  install -Dm644 "data/${_pkgname}.service" \
    "${pkgdir}/usr/lib/systemd/user/${_pkgname}.service"
  install -Dm644 data/config.toml "${pkgdir}/usr/share/doc/${_pkgname}/config.toml"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
