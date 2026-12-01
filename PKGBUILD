# Maintainer: Nauris Steins <me@naurissteins.com>
pkgname=sweeter-git
_pkgname=sweeter
pkgver=0.1.0.r0.g120262e
pkgrel=1
pkgdesc="Graphical greeter for greetd (git)"
arch=('x86_64')
url="https://github.com/sweetwm/sweeter"
license=('GPL-3.0-or-later')
options=('!debug')
depends=('glibc' 'wayland' 'libxkbcommon' 'cairo' 'pango' 'glib2'
         'libjpeg-turbo' 'greetd' 'cage')
makedepends=('git' 'meson' 'ninja' 'pkgconf' 'wayland-protocols' 'scdoc')
optdepends=('inter-font: the font the default theme asks for')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=('etc/sweeter/config.toml')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  if git describe --tags >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 \
      | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf 'r%s.%s' "$(git rev-list --count HEAD)" \
      "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$_pkgname"
  # system_files: /etc/sweeter/config.toml and the tmpfiles entry
  meson setup build --prefix=/usr --buildtype=release -Dsystem_files=true
  ninja -C build
}

package() {
  cd "$_pkgname"
  DESTDIR="$pkgdir" ninja -C build install
}
