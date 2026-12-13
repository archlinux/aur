# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth's llama.cpp fork, built from source for the ROCm python stack.
# Installed under /usr/lib/unsloth/llama.cpp so Studio can find it via
# UNSLOTH_LLAMA_CPP_PATH without ever overwriting the AUR-managed files.
# GPU architecture is NOT pinned: HIP/clang selects the build host's native
# target at compile time, so the package follows whatever ROCm stack is
# installed (no gfx90a-specific hardcoding).

pkgname=unsloth-llama.cpp-rocm-git
pkgver=b13146.r0.gb9f8a2b11
_commit=b9f8a2b11b3ce7fbc8e13e257ccc14fdcb101499
pkgrel=1
pkgdesc="Unsloth's llama.cpp fork with ROCm/HIP backend (host-native GPU target) - llama-server, quantize and ggml libraries"
arch=('x86_64')
url='https://github.com/unslothai/llama.cpp'
license=('MIT')
provides=('unsloth-llama.cpp')
conflicts=('unsloth-llama.cpp')
depends=(
  'glibc'
  'gcc-libs'
  'hip-runtime-amd'
  'rocblas'
  'hipblas'
  'hipblaslt'
  'python'
)
makedepends=(
  'git' 'cmake' 'ninja' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt'
  'python' 'patch' 'patchelf'
)
source=("llama.cpp::git+https://github.com/unslothai/llama.cpp.git#commit=$_commit")
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/llama.cpp"
  # The fork tags prebuilt nightlies as b<count>-mix-<sha>; use the tag when
  # reachable, otherwise <count>.g<sha> so every commit bumps pkgver.
  if _d=$(git describe --tags --long 2>/dev/null); then
    printf '%s' "$_d" | sed -E 's/^b([0-9]+)-mix-([0-9a-f]+)-([0-9]+)-g([0-9a-f]+)/b\1.r\3.g\4/'
  else
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$srcdir/llama.cpp"
  export HIP_PATH=/opt/rocm
  export ROCM_PATH=/opt/rocm
  export HIP_PLATFORM=amd
  export HIP_DEVICE_LIB_PATH=/opt/rocm/lib/llvm/amdgcn/bitcode
  export CMAKE_C_COMPILER=/opt/rocm/llvm/bin/clang
  export CMAKE_CXX_COMPILER=/opt/rocm/llvm/bin/clang++

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=/opt/rocm/llvm/bin/clang \
    -DCMAKE_CXX_COMPILER=/opt/rocm/llvm/bin/clang++ \
    -DCMAKE_CXX_FLAGS="-I/opt/rocm/include" \
    -DGGML_HIP=ON \
    -DBUILD_SHARED_LIBS=ON \
    -DLLAMA_BUILD_TESTS=OFF \
    -DLLAMA_BUILD_EXAMPLES=OFF \
    -DLLAMA_BUILD_SERVER=ON \
    -DLLAMA_BUILD_BORINGSSL=ON \
    -DGGML_OPENMP=OFF \
    -DGGML_RPC=ON \
    -DGGML_HIP_ROCWMMA_FATTN=OFF \
    -DGGML_NATIVE=OFF \
    -DGGML_STATIC=OFF \
    -DGGML_BACKEND_DL=ON \
    -DGGML_CPU_ALL_VARIANTS=ON \
    -DLLAMA_CURL=OFF
  cmake --build build
}

package() {
  cd "$srcdir/llama.cpp"
  local _dest="$pkgdir/usr/lib/unsloth/llama.cpp"
  install -dm755 "$_dest/build/bin"
  # Runtime binaries + shared libs (libggml*, backend modules).
  install -Dm755 build/bin/llama-server "$_dest/build/bin/llama-server"
  install -Dm755 build/bin/llama-quantize "$_dest/build/bin/llama-quantize"
  install -Dm755 build/bin/llama-bench "$_dest/build/bin/llama-bench" 2>/dev/null || true
  local so
  for so in build/bin/*.so*; do
    [[ -e "$so" ]] && install -Dm755 "$so" "$_dest/build/bin/${so##*/}"
  done
  # HIP clang bakes its build-path and compiler lib dirs into RUNPATH; strip
  # the stale srcdir entries and keep only the relocatable + ROCm runtime dirs.
  find "$_dest/build/bin" -maxdepth 1 -type f \( -name '*.so*' -o -perm -u+x \) \
    -exec patchelf --force-rpath --set-rpath '$ORIGIN:/opt/rocm/lib' {} + 2>/dev/null || true
  # Top-level symlinks expected by unsloth_zoo / Studio.
  ln -s build/bin/llama-server "$_dest/llama-server"
  ln -s build/bin/llama-quantize "$_dest/llama-quantize"
  # GGUF conversion scripts used by unsloth's save_pretrained_gguf().
  install -Dm644 convert_hf_to_gguf.py "$_dest/convert_hf_to_gguf.py"
  install -Dm644 convert_lora_to_gguf.py "$_dest/convert_lora_to_gguf.py"
  ln -s convert_hf_to_gguf.py "$_dest/convert-hf-to-gguf.py"
  if [[ -d gguf-py ]]; then
    cp -a gguf-py "$_dest/gguf-py"
  fi
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package provides Unsloth's llama.cpp fork built with the ROCm/HIP
backend (native GPU target of the build host). Point Studio at it with:
  UNSLOTH_LLAMA_CPP_PATH=/usr/lib/unsloth/llama.cpp
EOF
}
