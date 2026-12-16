# Maintainer: Premysl Srubar <premysl.srubar[äT]gmail(.)com>
# Contributor: envolution
# Contributor: txtsd <aur.archlinux@ihavea.quest>
_pkgname=llama-cpp-python
_verprefix=0.3.38
pkgname=python-llama-cpp-cuda-git
pkgrel=1
pkgver=0.3.38.r2192.c4efd1b3
pkgdesc="Python bindings for llama.cpp (git version with CUDA support)"
arch=(x86_64)
provides=(python-llama-cpp python-llama-cpp-cuda)
conflicts=(python-llama-cpp python-llama-cpp-cuda)
url="https://github.com/abetlen/llama-cpp-python"
license=(MIT)
depends=(
  python-typing_extensions
  python-numpy
  python-diskcache
  cuda
  nvidia-utils
  python-transformers
  python-jinja
  python-huggingface-hub
  python-requests
  python-openai
)
optdepends=(
  uvicorn # python-uvicorn
  python-fastapi
  python-pydantic-settings
  python-sse-starlette
  python-pyaml
)
makedepends=(
  git
  python-scikit-build
  python-installer
  python-build
  python-wheel
  python-scikit-build-core
  gcc15
)
checkdepends=(
  python-pytest
  python-huggingface-hub
  python-scipy
  python-httpx
  python-fastapi
  python-sse-starlette
  #python-sse-starlette-context #missing but tests don't seem to require it
  python-pydantic-settings
)
source=("${_pkgname}::git+https://github.com/abetlen/llama-cpp-python.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf "%s.r%s.%s" "$_verprefix" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  git submodule update --init --recursive
}

build() {
  cd "$_pkgname"
  PREFIX=/usr

  # makepkg exports SOURCE_DATE_EPOCH, which makes ggml default GGML_NATIVE=OFF
  # (leaving only makepkg's generic -march=x86-64 -mtune=generic flags and thus
  # no AVX/AVX2/AVX512 in libggml-cpu.so). Force native CPU + tune, matching
  # -DCMAKE_CUDA_ARCHITECTURES=native.
  CFLAGS="${CFLAGS//-mtune=generic/-mtune=native}"
  CXXFLAGS="${CXXFLAGS//-mtune=generic/-mtune=native}"
  export CFLAGS CXXFLAGS

  CMAKE_ARGS="-DGGML_CUDA=on -DGGML_NATIVE=on -DCUDAToolkit_ROOT=/opt/cuda -DCMAKE_CUDA_ARCHITECTURES=native" \
    NVCC_CCBIN='gcc-15' \
    python -m build --wheel --no-isolation
}

check() {
  cd "$_pkgname"
  #python -m pytest
}

package() {
  cd "$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -D -m644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
