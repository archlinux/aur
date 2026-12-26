# Maintainer: SoftExpert <softexpert at gmail dot com>

pkgname=kdockw-bin
pkgver=0.8.1
pkgrel=0.1
_beta=
arch=(x86_64)
pkgdesc='A customizable KDE Plasma 6 dock for Wayland, with parabolic zoom, grouped apps, and live previews of open and minimized windows.'
arch=('x86_64')
url='https://thicking.github.io/kdockw/'
license=('GPL-3.0-or-later')
provides=(kdockw)
conflicts=(kdockw)
depends=(
  'glibc'
  'kirigami-addons'
  'plasma-workspace'
  'kpipewire'
  'hicolor-icon-theme'
  'kirigami'
  'knotifications'
  'kjobwidgets'
  'kxmlgui'
  'layer-shell-qt'
  'kconfig'
  'kio'
  'kcrash'
  'kglobalaccel'
  'qt6-base'
  'kcoreaddons'
  'qt6-base'
  'wayland'
  'libstdc++'
  'kiconthemes'
  'ki18n'
  'kdbusaddons'
  'kcolorscheme'
  'kservice'
  'kwindowsystem'
  'qt6-declarative'
  )
optdepends=()
makedepends=('binutils')
options=(
	!strip     # Stripping symbols would break the binary
	!emptydirs # Remove empty directories from package because why not
)
source_x86_64=("${pkgname%-bin}-${pkgver}.deb::https://github.com/thicking/${pkgname%-bin}/releases/download/${pkgname%-bin}-v${pkgver}${_beta}/${pkgname%-bin}-${pkgver}${_beta}-debian-13.deb")
sha256sums_x86_64=('c6ab1af187a6144d9e05011fd38bb4bdc47faf00dd4cbdaa763e246cca9af888')

prepare() {
    ar x "${srcdir}/${pkgname%-bin}-${pkgver}.deb"
    tar xf data.tar.xz
}

package() {
    install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" "${pkgdir}/usr/bin/${pkgname%-bin}"

    cp -r "${srcdir}/usr/share" "${pkgdir}/usr/share"
}

# vim:set ts=8 sts=2 sw=2 et:
