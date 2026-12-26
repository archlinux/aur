# Maintainer: uwuclxdy
pkgname=coopmat-layer-git
pkgver=r23.fba7d1f
pkgrel=3
pkgdesc="Vulkan cooperative matrix emulation layer"
arch=('x86_64' 'aarch64')
url="https://github.com/doitsujin/coopmat-layer"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'vulkan-icd-loader')
makedepends=('git' 'meson' 'vulkan-headers')
provides=('coopmat-layer')
conflicts=('coopmat-layer')
source=("git+https://github.com/doitsujin/coopmat-layer.git"
        "git+https://github.com/KhronosGroup/SPIRV-Headers.git")
install=coopmat-layer-git.install
sha256sums=('SKIP'
            'SKIP')

pkgver() {
  cd "$srcdir/coopmat-layer"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/coopmat-layer"
  git submodule init
  git config submodule.SPIRV-Headers.url "$srcdir/SPIRV-Headers"
  git -c protocol.file.allow=always submodule update
}

build() {
  cd "$srcdir/coopmat-layer"
  meson setup build --prefix=/usr
  meson compile -C build
}

package() {
  cd "$srcdir/coopmat-layer"
  DESTDIR="${pkgdir}" meson install -C build
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
