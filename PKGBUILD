# Maintainer: Seined Koda <seinedk@gmail.com>
# Maintainer: Kainoa Kanter <kainoa@t1c.dev>
pkgname=kisel
pkgver=1.6.0
pkgrel=3
pkgdesc="Efficient launch of Windows programs"
arch=('x86_64')
url="https://github.com/seinedkoda/kisel"
license=('GPL-3.0-or-later')

options=('!debug' 'strip')

depends=(
  'qt6-base'
  'qt6-svg'
  'python'
  'icoutils'
  'libgcc'
  'libstdc++'
)

optdepends=(
  'wine: A compatibility layer for running Windows programs'
  'winetricks: Additional scripts for working with Wine prefix'
  'mangohud: Overlay for monitoring FPS, temperature, CPU/GPU load'
  'obs-vkcapture: Vulkan game capture plugin for OBS'
  'gamescope: SteamOS session compositing window manager'
)

makedepends=(
  'cmake'
  'ninja'
  'qt6-tools'
  'vulkan-headers'
)

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('7ac1fe9cecfb5182aac3bdce3ecd59115f28b97c91461a8c109d72877c08c25c')

build() {
  cmake -B build -S "${pkgname}-${pkgver}" \
    -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr

  cmake --build build -j $(nproc)
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
