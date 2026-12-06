# PKGBUILD forked from https://aur.archlinux.org/packages/neocmakelsp by:
# SteinGates <???> -- reading steiner
# Maintainer: ilovemikael <itsmeguys2247 at gmail dot com>
_pkgname=neocmakelsp
pkgname=neocmakelsp-git
pkgver=0.12.0.r18.g10f18ae
pkgrel=1
pkgdesc='CMake LSP implementation based on Tower and Tree-sitter'
arch=('x86_64' 'aarch64')
url='https://github.com/neocmakelsp/neocmakelsp'
license=('MIT')
makedepends=('ninja' 'meson' 'rust' 'python')
depends=('cmake')
source=(git+https://github.com/neocmakelsp/neocmakelsp)
options=(!lto)
b2sums=('SKIP')

pkgver() {
  cd $_pkgname
  git describe --long --tags | sed -E 's/^v//;s/([^-]*-g)/r\1/;s/-/./g'
}

build() {
  cd ${_pkgname}
  arch-meson build
  ninja -C build
}

package() {
  cd ${_pkgname}
  DESTDIR="$pkgdir" ninja -C build install
}
