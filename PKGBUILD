# Maintainer: twa022 <twa022 at gmail dot com>

_pkgname=xfwl4
pkgname=${_pkgname}-devel
pkgver=4.21.3
pkgrel=1
pkgdesc="Wayland compositor for xfce4 (development snapshot)"
arch=('x86_64' 'i686' 'armv7h' 'aarch64')
url="https://gitlab.xfce.org/xfce/xfwl4"
license=('GPL-3.0-or-later')
groups=('xfce4-devel')
conflicts=("${_pkgname}")
provides=("${_pkgname}=${pkgver}")
depends=('gtk3' 'xfconf>=4.21.2' 'libxfce4ui>=4.21.4' 'libdisplay-info' 'libdrm' 'libinput' 'mesa' 'pixman'
         'seatd' 'libxkbcommon' 'xorg-xwayland')
# Runtime only
depends+=('xfwm4' 'xfce4-settings>=4.21.3' 'xfdesktop>=4.21.0' 'libxfce4windowing>=4.20.7')
makedepends=('cargo' 'rust' 'meson' 'gettext')
source=("https://archive.xfce.org/src/xfce/$_pkgname/${pkgver%.*}/${_pkgname}-${pkgver}.tar.xz")
sha256sums=('96e204c421c7491978e3c2481677337d0476d7c35a7b218bbb536764d43a554a')

build() {
  local meson_options=(
    -Duse-system-gettext=true
  )

  arch-meson "${_pkgname}-${pkgver}" build "${meson_options[@]}"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
  # Make it easier to differentiate the xfwl4 session from the 
  # xfce4 4.20 on labwc session (This shouldn't be necessary after 4.22)
  sed -i 's:(Wayland):(xfwl4):' "$pkgdir"/usr/share/wayland-sessions/xfwl4.desktop
}
