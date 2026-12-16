# Maintainer: twa022 <twa022 at gmail dot com>

_pkgname=polo-tweaks
pkgname=${_pkgname}-git
pkgver=1.1.0.r0.g102952c
pkgrel=1
pkgdesc="Settings program for Polo wayland compositor"
arch=('x86_64')
url="https://github.com/mate-desktop/polo-tweaks"
license=('GPL-3.0-or-later')
depends=('polo' 'mate-desktop>=1.29.3')
makedepends=('vala' 'meson' 'git')
provides=("${_pkgname}=${pkgver%%.r*}")
conflicts=("${_pkgname}")
source=("${_pkgname}::git+${url}")
b2sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  git describe --long | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
  local meson_options=(
  )
  arch-meson "${_pkgname}" build "${meson_options[@]}"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
