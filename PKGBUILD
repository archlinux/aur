# Maintainer: Kevin Masson <hi@oktomus.com>
# Maintainer: Alex Hirzel <alex at hirzel period us>
# Maintainer: Chuyan Zhang <develop at zcy dot moe>

_pkgname=tev
pkgname=${_pkgname}
pkgver=2.14.0
pkgrel=2
pkgdesc="High dynamic range (HDR) image viewer for people who care about colors"
arch=("i686" "x86_64" "arm")
url="https://github.com/Tom94/tev"
license=('GPL3')
depends=("dbus" "hicolor-icon-theme" "libc++" "libc++abi" "libglvnd" "libxrandr" "libxinerama" "libxcursor" "libxi" "libxkbcommon" "wayland")
makedepends=("clang" "cmake" "git" "nasm" "ninja" "wayland-protocols")
provides=("tev")
conflicts=("tev")
source=("${_pkgname}::git+${url}.git#tag=v${pkgver}"
        "nanogui.patch")
md5sums=("SKIP"
         "905bd839435e19dfed377059fef27bc6")
options=(!lto)

prepare() {
  git -C "${_pkgname}" submodule update --init --recursive --force
  patch -Np1 -d "${_pkgname}" < "${srcdir}/nanogui.patch"
  mkdir -p "${_pkgname}/build"
}

build() {
  cd "${_pkgname}/build" || exit 1

  # Module scanning makes CMake >= 4.5 build libstdc++'s std module with -stdlib=libc++,
  # which breaks the configure checks (e.g. GDCM's byteswap detection)
  cmake -DCMAKE_INSTALL_PREFIX="${pkgdir}/usr" \
    -DCMAKE_C_COMPILER=clang \
    -DCMAKE_CXX_COMPILER=clang++ \
    -DCMAKE_CXX_SCAN_FOR_MODULES=OFF \
    -GNinja \
    ..
  cmake --build .
}

package() {
  cmake --build "${_pkgname}/build" --target install
  install -Dm644 "${_pkgname}/LICENSE.txt" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
