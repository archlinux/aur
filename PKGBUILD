# The package follows the ggml version of the distribution repos on its own:
# pkgver is taken from the sync database (or the installed ggml) at build time,
# so nobody has to bump it. When ggml is upgraded, the bundled pacman hook
# reminds to rebuild this backend against the new version.

_ggmlver() {
  local v
  v=$(LC_ALL=C pacman -Si ggml 2>/dev/null | awk '/^Version/ {print $3; exit}')
  [[ -n $v ]] || v=$(LC_ALL=C pacman -Q ggml 2>/dev/null | awk '{print $2}')
  v=${v#*:}
  echo "${v%-*}"
}

pkgname=ggml-cuda-12.9
pkgver=$(_ggmlver)
pkgver=${pkgver:-1.0.0}
pkgrel=2
pkgdesc="ggml CUDA backend built against CUDA 12.9 for Maxwell/Pascal/Volta GPUs (sm_50–sm_70), follows the repo ggml version"
arch=(x86_64)
url="https://github.com/ggml-org/ggml"
license=(MIT)
depends=("ggml>=$pkgver" cuda-12.9 gcc-libs glibc)
makedepends=(cmake ninja gcc14)
provides=(ggml-cuda)
conflicts=(ggml-cuda)
source=("ggml-$pkgver.tar.gz::https://github.com/ggml-org/ggml/archive/refs/tags/v$pkgver.tar.gz"
        ggml-cuda-12.9.hook)
# The tarball version changes with the repo ggml, so it cannot be pinned here.
sha256sums=('SKIP'
            'SKIP')

build() {
  export PATH=/opt/cuda/bin:$PATH
  cmake -S "ggml-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DGGML_BACKEND_DL=ON \
    -DGGML_NATIVE=OFF \
    -DGGML_CUDA=ON \
    -DCMAKE_CUDA_ARCHITECTURES="50-real;52-real;60-real;61-real;70-real" \
    -DCUDAToolkit_ROOT=/opt/cuda \
    -DCMAKE_CUDA_HOST_COMPILER=/usr/bin/g++-14 \
    -DGGML_CUDA_NCCL=OFF \
    -DCMAKE_SKIP_RPATH=ON
  cmake --build build --target ggml-cuda
}

package() {
  local lib
  lib=$(find "$srcdir/build" -name 'libggml-cuda.so' | head -1)
  install -Dm755 "$lib" "$pkgdir/usr/lib/ggml/libggml-cuda.so"
  install -Dm644 ggml-cuda-12.9.hook "$pkgdir/usr/share/libalpm/hooks/ggml-cuda-12.9.hook"
  install -Dm644 "ggml-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
