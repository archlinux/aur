# Maintainer: Toni500 <tonino512@linuxmail.org>
pkgname="oshot-git"
_pkgname="oshot"
pkgver=0.5.0.rc3.r14.ab217d4
pkgrel=1
pkgdesc="A fast and lightweight screenshot tool for extracting text on the fly (git)"
arch=('x86_64' 'aarch64')
url="https://github.com/Toni500github/oshot"
license=('BSD-3-Clause')
depends=(
  'libx11'
  'libxrandr'
  'libpng'
  'sdl3'
  'tesseract'
  'zbar'
  'libayatana-appindicator'
)
makedepends=('base-devel' 'cmake' 'git')
optdepends=(
	'grim: wlroots-based compositor screen capture'
	'wl-clipboard: Wayland clipboard'
)
conflicts=('oshot' 'oshot-bin')
source=("git+${url}.git")
sha256sums=("SKIP")

pkgver() {
    cd "${srcdir}/${_pkgname}"
    git describe --tags --long --abbrev=7 | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g'
}

build() {
    cd "${srcdir}/${_pkgname}"
    cmake -B build -S . \
      -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_INSTALL_PREFIX=/usr \
      -DDISABLE_PLUGINS=OFF

    cmake --build build
}

package() {
    cd "${srcdir}/${_pkgname}"
    DESTDIR="${pkgdir}" cmake --install build
}
