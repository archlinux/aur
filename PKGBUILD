# Maintainer: Neal <neal@example.com>

pkgname=magnifico-bin
pkgver=1.0.6
pkgrel=1
pkgdesc='Native GNOME disk cleaner built with Rust, GTK 4 and libadwaita (prebuilt RPM)'
arch=('x86_64')
url='https://github.com/wfpaisa/Magnifico'
license=('MIT')
depends=(
  'glibc'
  'gcc-libs'
  'glib2'
  'gtk4'
  'libadwaita>=1.5'
)
optdepends=(
  'pacman-contrib: remove old package versions (paccache)'
  'flatpak: remove unused Flatpak runtimes'
  'docker: remove Docker leftovers'
  'polkit: run system cleanup tasks as root'
)
provides=("magnifico=${pkgver}")
conflicts=('magnifico')
options=('!strip' '!debug')
noextract=("magnifico-${pkgver}-1.x86_64.rpm")

_pkgid='io.github.wfpaisa.Magnifico'
_release="https://github.com/wfpaisa/Magnifico/releases/download/v${pkgver}"

source_x86_64=(
  "${_release}/magnifico-${pkgver}-1.x86_64.rpm"
  "${url}/raw/v${pkgver}/LICENSE"
)
sha256sums_x86_64=(
  '3af46d6af228af292eed87d4a90863949e138ac0912db0a2221c9323e418471c'
  '93fc6fa1da7957082d4aeb6212d2be80dbb770ab4b85e276c318682b3a46bed0'
)

package() {
  bsdtar -xf "${srcdir}/magnifico-${pkgver}-1.x86_64.rpm" -C "${pkgdir}" \
    ./usr/bin/magnifico \
    "./usr/share/applications/${_pkgid}.desktop" \
    "./usr/share/metainfo/${_pkgid}.metainfo.xml" \
    "./usr/share/icons/hicolor/scalable/apps/${_pkgid}.svg" \
    "./usr/share/icons/hicolor/symbolic/apps/${_pkgid}-symbolic.svg"

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
