# Maintainer : MorsMortium <morsmortium@disroot.org>

_pkgname=dry
pkgname=${_pkgname}-git
pkgver=r370.99e011d
pkgrel=1
pkgdesc='Dry – a bare bones fork of Urho3D – is a FOSS cross-platform 2D and 3D game engine implemented in C++'
arch=('x86_64')
url="https://gitlab.com/luckeyproductions/${_pkgname}"
license=('MIT')
depends=('xorg-server')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
makedepends=('git' 'cmake3-bin')
sha512sums=('SKIP')
source=("${pkgname}::git+${url}.git")
options=(!strip !lto)

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${srcdir}/${pkgname}"
  DRY_CMAKE=3 ./script/cmake_generic.sh build -D VIDEO_WAYLAND=OFF -D DRY_SAMPLES=0
  cmake3 --build build --parallel "$(nproc)"
}

package() {
  cd "${srcdir}/${pkgname}"

  find . -type l -print0 |
  while IFS= read -r -d '' File; do
    Target=$(realpath "$File")

    if [[ -d "$Target" ]]; then
      rm "$File"
      mkdir -p "$File"
      cp -a "$Target"/. "$File"/
    elif [[ -f "$Target" ]]; then
      rm "$File"
      cp -a "$Target" "$File"
    fi
  done

  install -dm755 "${pkgdir}/opt/dry"
  cp -a build/bin build/include build/lib "${pkgdir}/opt/dry/"

  find "${pkgdir}/opt/dry/" -name "*.c" -type f -delete
  find "${pkgdir}/opt/dry/" -name "*.cpp" -type f -delete
  find "${pkgdir}/opt/dry/" -name "CMakeLists.txt" -type f -delete
}
