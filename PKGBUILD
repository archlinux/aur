# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth's whisper.cpp fork, built from source with its own bundled ggml
# (full build, no runtime dependency on the llama.cpp package) and ROCm/HIP
# backend. GPU target is the build host's native architecture (no pinning).
# Installed under /usr/lib/unsloth/whisper.cpp so Studio can find it via
# UNSLOTH_WHISPER_CPP_PATH.

pkgname=unsloth-whisper.cpp-rocm-git
pkgver=v1.9.5.r0.gaadc60b9
_commit=aadc60b91fa111c1a16dd0c833ab36d13e818bbe
pkgrel=1
pkgdesc="Unsloth's whisper.cpp fork with ROCm/HIP backend (host-native GPU target, full bundled ggml)"
arch=('x86_64')
url='https://github.com/unslothai/whisper.cpp'
license=('MIT')
provides=('unsloth-whisper.cpp')
conflicts=('unsloth-whisper.cpp')
depends=('glibc' 'gcc-libs' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt')
makedepends=('git' 'cmake' 'ninja' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt' 'patchelf')
source=("whisper.cpp::git+https://github.com/unslothai/whisper.cpp.git#commit=$_commit")
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/whisper.cpp"
  if _d=$(git describe --tags --long 2>/dev/null); then
    # v1.9.6-unsloth.17-N-gSHA -> v1.9.6.rN.gSHA
    printf '%s' "$_d" | sed -E 's/^(v[0-9.]+)-unsloth\.[0-9]+-([0-9]+)-g([0-9a-f]+)/\1.r\2.g\3/'
  else
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$srcdir/whisper.cpp"
  export HIP_PATH=/opt/rocm
  export ROCM_PATH=/opt/rocm
  export HIP_PLATFORM=amd
  export HIP_DEVICE_LIB_PATH=/opt/rocm/lib/llvm/amdgcn/bitcode

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=/opt/rocm/llvm/bin/clang \
    -DCMAKE_CXX_COMPILER=/opt/rocm/llvm/bin/clang++ \
    -DCMAKE_CXX_FLAGS="-I/opt/rocm/include" \
    -DBUILD_SHARED_LIBS=ON \
    -DGGML_HIP=ON \
    -DGGML_NATIVE=OFF \
    -DGGML_BACKEND_DL=ON \
    -DGGML_CPU_ALL_VARIANTS=ON \
    -DWHISPER_BUILD_SERVER=ON \
    -DWHISPER_BUILD_EXAMPLES=ON \
    -DWHISPER_BUILD_TESTS=OFF
  cmake --build build
}

package() {
  cd "$srcdir/whisper.cpp"
  local _dest="$pkgdir/usr/lib/unsloth/whisper.cpp"
  install -dm755 "$_dest/build/bin"
  install -Dm755 build/bin/whisper-server "$_dest/build/bin/whisper-server"
  install -Dm755 build/bin/whisper-cli "$_dest/build/bin/whisper-cli" 2>/dev/null || true
  local so
  for so in build/bin/*.so*; do
    [[ -e "$so" ]] && install -Dm755 "$so" "$_dest/build/bin/${so##*/}"
  done
  find "$_dest/build/bin" -maxdepth 1 -type f \( -name '*.so*' -o -perm -u+x \) \
    -exec patchelf --force-rpath --set-rpath '$ORIGIN:/opt/rocm/lib' {} + 2>/dev/null || true
  ln -s build/bin/whisper-server "$_dest/whisper-server"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package provides Unsloth's whisper.cpp fork with its own bundled ggml
(full build) and a ROCm/HIP backend (host-native GPU target). Point Studio at it with:
  UNSLOTH_WHISPER_CPP_PATH=/usr/lib/unsloth/whisper.cpp
EOF
}
