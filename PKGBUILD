#Maintainer: Yoong Jin <solomoncyj@gmail.com>

pkgname=av1gpu
pkgver=0.13.0
pkgrel=1
pkgdesc='CUDA AV1 still-image (AVIF) encoder'
arch=('x86_64')
url='https://github.com/maddog107/av1gpu'
license=('BSD-2-Clause')
depends=(
  'cuda'
  'gcc-libs'
  'glibc'
  'libjpeg-turbo'
  'libpng'
  'libwebp'
)
makedepends=(
  'cmake'
  'ninja'
)
checkdepends=(
  'aom'
  'dav1d'
  'python'
)
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('05b88514bd8a7412e5c6c184b26c970a08eb6f58147d8248fee5f9dca20ca336')

build() {
  export CUDA_PATH=/opt/cuda
  export PATH="/opt/cuda/bin:$PATH"

  local _cmake_args=(
    -S "$pkgname-$pkgver"
    -B build
    -G Ninja
    -DCMAKE_BUILD_TYPE=Release
    -DCMAKE_INSTALL_PREFIX=/usr
    -DCUDAToolkit_ROOT=/opt/cuda
    -Wno-dev
  )

  # Default to native GPU architecture when an NVIDIA GPU is present for much
  # faster builds; set CMAKE_CUDA_ARCHITECTURES="" for a portable multi-arch
  # build (Turing through Blackwell) or specify targets (e.g. "89").
  if [[ -n "${CMAKE_CUDA_ARCHITECTURES+x}" ]]; then
    if [[ -n "$CMAKE_CUDA_ARCHITECTURES" ]]; then
      _cmake_args+=(-DCMAKE_CUDA_ARCHITECTURES="$CMAKE_CUDA_ARCHITECTURES")
    fi
  elif nvidia-smi -L &>/dev/null; then
    _cmake_args+=(-DCMAKE_CUDA_ARCHITECTURES=native)
  fi

  cmake "${_cmake_args[@]}"
  cmake --build build
}

check() {
  if nvidia-smi -L &>/dev/null; then
    ctest --test-dir build --output-on-failure
  else
    ctest --test-dir build --output-on-failure \
      -R '^(fuzz_dav1d_aomdec|fuzz_lossless|avif_alpha|help_lists_options)$'
  fi
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 "$pkgname-$pkgver/THIRD_PARTY_NOTICES.md" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
