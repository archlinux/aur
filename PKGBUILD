# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=opencl-icd-loader
pkgver=2026.12.21
pkgrel=1
pkgdesc="The OpenCL ICD Loader project."
arch=('x86_64')
url="https://github.com/KhronosGroup/OpenCL-ICD-Loader"
license=('Apache-2.0')
depends=('glibc')
makedepends=(
  'cmake'
  'opencl-headers'
)
optdepends=('opencl-driver: packaged opencl driver')
provides=('libOpenCL.so' 'ocl-icd')
conflicts=('ocl-icd')
source=("OpenCL-ICD-Loader-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0fa722b38637df38b38bb7298bdc3b23c24c78adcf7d0db2112f77d1675c84c1')

build() {
  cmake -B build -S "OpenCL-ICD-Loader-$pkgver" \
    -DCMAKE_BUILD_TYPE='RelWithDebInfo' \
    -DCMAKE_INSTALL_PREFIX='/usr' \
    -Wno-author
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
