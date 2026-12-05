# Maintainer: Julien Virey <julien.virey+aur@gmail.com>

pkgname="termite-git"
pkgver=16.17.r0.g8f34a03
pkgrel=1
pkgdesc='A simple VTE-based terminal'
url="https://github.com/BarbUk/termite"
license=('LGPL-2.0-or-later')
arch=('x86_64')

depends=(
  'gnutls'
  'gtk3'
  'pcre2'
  'vte-common'
)
makedepends=(
  'git'
  'glib2-devel'
  'gperf'
  'meson'
)

provides=("${pkgname%-git}=${pkgver%%.r*}")
conflicts=("${pkgname%-git}")

source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

backup=(etc/xdg/termite/config)

pkgver() {
  cd "$pkgname"
  git describe --long --tags --exclude='*[a-zA-Z][a-zA-Z]*' \
    | sed -E 's/^v//;s/([^-]*-g)/r\1/;s/-/./g'
}

build() {
  arch-meson --wrap-mode=forcefallback build "-Dvte:_systemd=${USE_SYSTEMD:-true}" "$pkgname"
  meson compile -C build
}

package() {
  meson install -C build --skip-subprojects vte --destdir "$pkgdir"
}
