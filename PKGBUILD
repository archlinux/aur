# Maintainer: Radu Potop <radu@wooptoo.com>

pkgname=gufo
pkgver=0.45.0
pkgrel=3
pkgdesc="Fast inference engine for AMD APUs (gfx115x)"
arch=(x86_64)
url='https://github.com/gufo-org/gufo'
license=('MIT')

depends=(
  curl
  ffmpeg
  libgcc
  libgomp
  libstdc++
  glibc
  hip-runtime-amd
  hipblas
  hipblaslt
  icu
  libjpeg-turbo
  libpng
  libwebp
  openssl
  rocblas
)
optdepends=(
  'xrt: AMD XDNA NPU offload'
  'xrt-plugin-amdxdna: AMD XDNA NPU offload'
)
makedepends=(
  cargo
  cmake
  git
  hipcub
  ninja
  pkgconf
  python
  rocm-llvm
  rocprim
  rocwmma
  xrt
)
# GCC host objects and ROCm Clang HIP objects use different LTO formats.
options=(!lto !debug)
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=('e9d217aa4b54591a51d6ae8fec9d43e48b168c85e8dee15d2044ab78f88a55e8')

build() {
  # HIP's __noinline__ macro conflicts with GCC 16's <format> attributes.
  # Load the standard header before HIP headers in host C++ translation units.
  CXXFLAGS+=' -include format'

  cmake -S "${srcdir}/${pkgname}-${pkgver}" -B build \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_CXX_FLAGS="${CXXFLAGS}" \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_PREFIX_PATH=/opt/rocm \
    -DCMAKE_HIP_COMPILER=/opt/rocm/lib/llvm/bin/clang++ \
    -DCMAKE_HIP_ARCHITECTURES="gfx1150;gfx1151" \
    -DENGINE_ENABLE_HIP=ON \
    -DBUILD_TESTING=OFF \
    -DGUFO_BUILD_TOOLS=OFF \
    -DGUFO_RELEASE_VERSION="${pkgver}" \
    -DGUFO_REVISION="v${pkgver}" \
    -DGUFO_FFMPEG_EXECUTABLE=/usr/bin/ffmpeg \
    -DGUFO_FFPROBE_EXECUTABLE=/usr/bin/ffprobe

  # Do not hardcode the --parallel value here.
  # Set MAKEFLAGS in /etc/makepkg.conf instead.
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
# vim:set ts=2 sw=2 et:
