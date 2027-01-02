# Maintainer: ChoiHaram <altitudinem@gmail.com>
pkgname=libhinawa-git
pkgver=4.0.2.r7.gde0cdbd
pkgrel=1
pkgdesc="GObject introspection library for Linux FireWire subsystem (Git version)"
arch=('x86_64')
url="https://git.kernel.org/pub/scm/libs/ieee1394/libhinawa.git/"
license=('LGPL-2.1-or-later')
depends=('glib2' 'glibc')
makedepends=('meson' 'gobject-introspection' 'glib2-devel' 'git')
provides=("libhinawa")
conflicts=("libhinawa")
source=("git+https://git.kernel.org/pub/scm/libs/ieee1394/libhinawa.git")
sha256sums=('SKIP')

pkgver() {
  cd "libhinawa"
  git describe --long --tags | sed 's/^libhinawa-//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  arch-meson "libhinawa" build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
  install -Dm644 "libhinawa/COPYING" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
