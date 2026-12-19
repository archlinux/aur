# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=vkfft
pkgver=1.3.4
pkgrel=1
pkgdesc='GPU FFT library for Vulkan, CUDA, HIP, OpenCL and Level Zero'
arch=(any)
url=https://github.com/DTolm/VkFFT
license=(MIT)
checkdepends=(gcc opencl-headers ocl-icd)
optdepends=('cuda: CUDA backend' 'vulkan-headers: Vulkan backend headers' 'glslang: Vulkan shader compilation' 'opencl-headers: OpenCL backend headers' 'ocl-icd: OpenCL backend loader' 'hip-runtime-amd: HIP backend' 'level-zero-loader: Level Zero backend')
source=(vkfft-v1.3.4.tar.gz::https://github.com/DTolm/VkFFT/archive/refs/tags/v1.3.4.tar.gz)
sha256sums=(b61055393adb3adc79009fe12401cbfbbdfba584e665e9c35fcbf4b32fb31f30)

check() {
  cd "VkFFT-$pkgver"
  # The library is header-only. Compile a consuming translation unit; device
  # execution is validated separately against the installed headers on a GPU.
  printf '#define VKFFT_BACKEND 3\n#include <vkFFT.h>\nint main() { return VkFFTGetVersion() == 10304 ? 0 : 1; }\n' > "$srcdir/consumer.cpp"
  c++ $CXXFLAGS -IvkFFT "$srcdir/consumer.cpp" $LDFLAGS -lOpenCL -o "$srcdir/consumer"
  "$srcdir/consumer"
}
package() {
  cd "VkFFT-$pkgver"
  install -d "$pkgdir/usr/include"
  cp -dR --no-preserve=ownership vkFFT/. "$pkgdir/usr/include/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
