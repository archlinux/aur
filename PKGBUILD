# Maintainer: twa022 <twa022 at gmail dot com>

_pkgname=xfwl4
pkgname=${_pkgname}-git
epoch=1
pkgver=4.21.1+259+gc60218b
pkgrel=1
pkgdesc="Wayland compositor for xfce4 (git checkout)"
arch=('x86_64' 'i686' 'armv7h' 'aarch64')
url="https://gitlab.xfce.org/xfce/xfwl4"
license=('GPL-3.0-or-later')
groups=('xfce4-git')
conflicts=("${_pkgname}")
provides=("${_pkgname}=${pkgver%%+*}")
depends=('gtk3' 'xfconf>=4.21.2' 'libxfce4ui>=4.21.8' 'libdisplay-info' 'libdrm' 'libinput' 'mesa' 'pixman'
         'seatd' 'libxkbcommon' 'xorg-xwayland')
# Runtime only
depends+=('xfwm4' 'xfce4-settings>=4.21.3' 'xfdesktop>=4.21.0' 'libxfce4windowing>=4.20.7')
makedepends=('cargo' 'rust' 'git' 'meson' 'gettext')
source=("${_pkgname}::git+${url}")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  git describe --long --tags | sed -r "s:^${_pkgname}.::;s/^v//;s/^xfce-//;s/-/+/g"
}

prepare() {
  cd ${_pkgname}
  
  git submodule init
  git submodule update
}

build() {
  local meson_options=(
    -Duse-system-gettext=true
  )

  arch-meson "${_pkgname}" build "${meson_options[@]}"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
  # Make it easier to differentiate the xfwl4 session from the 
  # xfce4 4.20 on labwc session (This shouldn't be necessary after 4.22)
  sed -i 's:(Wayland):(xfwl4):' "$pkgdir"/usr/share/wayland-sessions/xfwl4.desktop
}
