# Maintainer: Adam Wahab <awahab@busy.beaver.llc>

_name=llama.cpp
pkgname=${_name//./-}-vulkan-git
pkgver=r13185.62e9a6c569
pkgrel=1
pkgdesc='LLM inference in C/C++'
arch=(x86_64)
url=https://github.com/ggml-org/$_name
license=(MIT)
depends=(
  glibc
  libgcc
  libstdc++
  openssl
)
conflicts=($pkgname ggml)
provides=($pkgname ggml)
replaces=(
  llama-cpp
  llama-cpp-rocm
  llama-cpp-vulkan
)
makedepends=(
  cmake
  git
  ninja
  npm
)
options=('!debug')
source=(git+$url.git)
b2sums=('SKIP')

pkgver() {
  cd "$srcdir/$_name" || exit 1
  set -o pipefail
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  (
    cd "./$_name/ui/apps/chat"
    NPM_CONFIG_ALLOW_REMOTE=root npm ci --ignore-scripts
    npm run build
  )

  cmake -S $_name -B build -G Ninja \
      -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_INSTALL_PREFIX=/usr \
      -DLLAMA_BUILD_APP=OFF \
      -DLLAMA_BUILD_EXAMPLES=OFF \
      -DLLAMA_BUILD_SERVER=ON \
      -DLLAMA_BUILD_TESTS=OFF \
      -DLLAMA_BUILD_TOOLS=ON \
      -DLLAMA_BUILD_UI=ON \
      -DLLAMA_USE_SYSTEM_GGML=OFF \
      -DGGML_VULKAN=ON
  cmake --build build -j --config release
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm 644 $_name/LICENSE -t "${pkgdir}"/usr/share/licenses/${pkgname}
  mkdir -p "${pkgdir}"/usr/share/llama/models
}
