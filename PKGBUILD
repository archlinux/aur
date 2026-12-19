# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=stdgpu-git
pkgver=1.3.0.r285.g503c63a
pkgrel=1
pkgdesc='STL-like GPU containers with the CUDA backend'
arch=(x86_64)
url=https://github.com/stotko/stdgpu
license=(Apache-2.0)
depends=(cuda cccl libgcc libstdc++ glibc)
makedepends=(git cmake ninja gcc gtest benchmark)
provides=(stdgpu)
conflicts=(stdgpu)
source=(stdgpu::git+https://github.com/stotko/stdgpu.git system-test-libraries.patch)
sha256sums=(SKIP a3e3501f193792c5a875bb3bd2b04263364ee471a9302f70d16b8c328978486e)

pkgver() {
  cd stdgpu
  git describe --long --tags | sed 's/-/.r/;s/-/./'
}
prepare() {
  cd stdgpu
  patch -Np1 -i "$srcdir/system-test-libraries.patch"
}
build() {
  cmake -S stdgpu -B build -G Ninja \
    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=ON \
    -DCMAKE_C_COMPILER=gcc -DCMAKE_CXX_COMPILER=g++ \
    -DCMAKE_CUDA_HOST_COMPILER=g++ -DCMAKE_CUDA_ARCHITECTURES=all \
    -DSTDGPU_BACKEND=STDGPU_BACKEND_CUDA
  cmake --build build
}
check() {
  # CUDA tests require a GPU. Compile and execute the same upstream container
  # suite with OpenMP here; test the shipped CUDA backend separately on a GPU.
  cmake -S stdgpu -B build-openmp -G Ninja \
    -DCMAKE_BUILD_TYPE=Release -DSTDGPU_BACKEND=STDGPU_BACKEND_OPENMP \
    -DCMAKE_CXX_COMPILER=g++ -DSTDGPU_BUILD_BENCHMARKS=OFF
  cmake --build build-openmp
  OMP_NUM_THREADS=2 ctest --test-dir build-openmp --output-on-failure
  if [[ -e /dev/nvidiactl ]]; then
    ctest --test-dir build --output-on-failure
  fi
}
package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 stdgpu/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
