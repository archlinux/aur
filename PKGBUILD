# Maintainer: Wolfgang Popp <mail@wolfgang-popp.de>
# Contributor: Ulysses R. Ribeiro <ulyssesrr@gmail.com>

pkgname=llama-cpp-rocm-git
pkgver=r13000.8b8de44c28
pkgrel=1
pkgdesc='LLM inference in C/C++'
arch=(x86_64)
url=https://github.com/ggml-org/llama.cpp
license=(MIT)
depends=(
  glibc
  libgcc
  libstdc++
  openssl
  hipblas
)
conflicts=(llama-cpp)
provides=(llama-cpp)
replaces=(
  llama-cpp-rocm
  llama-cpp-vulkan
)
makedepends=(
  ccache
  cmake
  git
  ninja
)
source=("$pkgname::git+https://github.com/ggml-org/llama.cpp.git")
b2sums=('SKIP')

pkgver(){
  cd "$pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$pkgname"
  HIPCXX="$(hipconfig -l)/clang" HIP_PATH="$(hipconfig -R)" \
    cmake -S . -B build \
        -DGGML_HIP=ON \
        -DGPU_TARGETS="$(/opt/rocm/llvm/bin/amdgpu-arch)" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DLLAMA_BUILD_APP=OFF \
        -DLLAMA_BUILD_SERVER=ON \
        -DLLAMA_BUILD_UI=OFF \
        -DLLAMA_BUILD_EXAMPLES=OFF \
        -DLLAMA_BUILD_TESTS=OFF \
        -DGGML_NATIVE=ON \
        -DGGML_LTO=ON \
        -DGGML_HIP_GRAPHS=ON \
        -DGGML_HIP_MMQ_MFMA=ON \
        -DGGML_HIP_NO_VMM=ON \
        -DGGML_HIP_RCCL=OFF \
    && cmake --build build --parallel "$(nproc)"
}

package() {
  cd "$pkgname"
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm 644 LICENSE -t "${pkgdir}"/usr/share/licenses/${pkgname}
}

