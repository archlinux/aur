# Maintainer: twa022 <twa022 at gmail dot com>

pkgname=polo
pkgver=1.2.1
pkgrel=1
pkgdesc="Window manager, compositor, and session authority for the MATE Wayland desktop"
arch=('x86_64')
url="https://github.com/KeremSoke/polo/"
license=('GPL-3.0-or-later')
depends=('gtk3' 'gtk-layer-shell' 'wayland' 'libxkbcommon' 'libinput' 'libevdev'
         'seatd' 'systemd' 'libdisplay-info' 'lcms2' 'libcanberra' 'libsm' 'libice'
         'mate-desktop>=1.29.4' 'mate-session-manager>=1.29.0' 'libpulse' 'python-xlib'
         'python-pyyaml' 'json-glib' 'xdg-desktop-portal-gtk')
makedepends=('vala' 'meson' 'wayland-protocols')
# The only python files are tests; I think we can skip these
# makedepends+=('python-xlib' 'python-pyyaml')
optdepends=('xdg-desktop-portal-wlr: screen sharing'
            'xorg-xwayland: X11 applications'
            'mate-utils>=1.29.0: screenshots')
source=("${pkgname}-${pkgver}.tar.xz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.xz")
sha256sums=('a014ecd0c5a985ffdf7e111298487bc8ca951db665963f9758924e9fc532f89e')

build() {
  local meson_options=(
    -D tests=false
    -Dmate-session-manager-session=true
  )
  arch-meson "${pkgname}-${pkgver}" build "${meson_options[@]}"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
