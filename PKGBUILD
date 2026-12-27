# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: ShinKouyo <i@0x0f.dev>

# shellcheck shell=bash
# shellcheck disable=SC2034,SC2154

_gitrepo=Pins
_name=pins
pkgname="${_name}-git"
pkgver=2.4.9.r1.g69a36c4
pkgrel=1
pkgdesc="Create and edit app shortcuts"
arch=('x86_64')
url="https://github.com/fabrialberio/${_gitrepo}"
license=('GPL-3.0-or-later')
provides=("${_name}")
conflicts=("${_name}")
depends=('gtk4' 'libadwaita')
makedepends=('git' 'meson' 'ninja')
options=('!debug')

source=("${_gitrepo}::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_gitrepo" || exit 1
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  arch-meson "$_gitrepo" build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}

