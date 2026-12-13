# Maintainer: Michael Teuscher <michael.teuscher+aur@pm.me>
pkgname=libfprint-goodix-538d-git
_pkgdirname=libfprint
pkgver=1.94.100
pkgrel=1
pkgdesc="libfprint with Goodix 538d (goodixtls53xd) support — FpDevice + SIGFM matcher"
arch=(x86_64)
url="https://fprint.freedesktop.org/"
license=(LGPL)
depends=('libgusb>=0.3.0' nss pixman)
makedepends=(git gobject-introspection gtk-doc 'meson>=0.49.0' cmake pkg-config libgudev)
checkdepends=()
optdepends=()
provides=(libfprint libfprint-2.so libfprint-2.so=2.64 libfprint-goodix-521d libfprint-goodix-538d)
conflicts=(libfprint)
groups=(fprint)
source=("git+https://github.com/lbssousa/libfprint.git")
sha256sums=('SKIP')

prepare() {
  sed -i "/common_cflags = cc.get_supported_arguments(\[/a \    '-Wno-incompatible-pointer-types'," ${_pkgdirname}/meson.build
}

build() {

  local meson_options=(
    # Add virtual drivers for integration tests (e.g. in fprintd)
    -D drivers=all

    -D installed-tests=false
  )
  
  arch-meson $_pkgdirname build "${meson_options[@]}"
  meson compile -C build

}

package() {
  DESTDIR="$pkgdir" meson install -C build
}
