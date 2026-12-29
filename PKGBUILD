# Maintainer: Robert Fulton
_pkgname=digital-fish-tank
pkgname=${_pkgname}-git
# Bootstrap only; makepkg replaces this with the source's Git version.
pkgver=0.8.0.r1.g2debb03
pkgrel=1
pkgdesc='A living alien ecosystem with Vulkan graphics and desktop wallpaper modes'
arch=('x86_64')
url='https://github.com/rabfulton/digital-fish-tank'
license=('MIT' 'CC-BY-4.0')
depends=('glibc' 'libgcc' 'libstdc++' 'sdl2' 'sdl2_ttf' 'vulkan-icd-loader' 'libx11' 'libxext' 'wayland>=1.20' 'ttf-dejavu')
makedepends=('cmake' 'ninja' 'pkgconf' 'git' 'shaderc' 'vulkan-headers' 'wayland-protocols>=1.31')
optdepends=('vulkan-driver: a Vulkan driver for your GPU')
provides=('digital-fish-tank')
conflicts=('digital-fish-tank')
# Keep the existing release exporter's placeholder; the -git source follows main.
_source_ref="branch=main"
source=("${_pkgname}::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  local version
  version=$(git -C "${srcdir}/${_pkgname}" describe --long --tags \
    --match 'v[0-9]*' --match '[0-9]*') || return
  printf '%s\n' "${version#v}" | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cmake -S "${srcdir}/${_pkgname}" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF \
    -DTANK_VERSION="$(printf '%s\n' "$pkgver" | cut -d. -f1-3)" \
    -DTANK_WAYLAND_DESKTOP=ON \
    -DTANK_BUILD_PACKAGES=ON
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
