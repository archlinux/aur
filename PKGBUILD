# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth's audio.cpp fork, built from source with the ROCm/HIP backend.
# GPU target is the build host's native architecture (no pinning).
# eSpeak-ng is linked dynamically from the system package to avoid
# the GPL combination obligations of the vendored static build.
# Installed under /usr/lib/unsloth/audio.cpp so Studio can find it via
# UNSLOTH_AUDIO_CPP_PATH.

pkgname=unsloth-audio.cpp-rocm-git
pkgver=v0.9.4.r0.g39588d42
_commit=39588d42c4762e47f4a9cd111c89110d7b069abc
pkgrel=1
pkgdesc="Unsloth's audio.cpp fork with ROCm/HIP backend (host-native GPU target) - audiocpp_server"
arch=('x86_64')
url='https://github.com/unslothai/audio.cpp'
license=('Apache-2.0')
provides=('unsloth-audio.cpp')
conflicts=('unsloth-audio.cpp')
depends=(
  'glibc' 'gcc-libs' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt'
  'espeak-ng'
)
makedepends=(
  'git' 'cmake' 'ninja' 'gcc>=13' 'hip-runtime-amd' 'rocblas' 'hipblas'
  'hipblaslt' 'espeak-ng' 'patchelf'
)
source=("audio.cpp::git+https://github.com/unslothai/audio.cpp.git#commit=$_commit")
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/audio.cpp"
  if _d=$(git describe --tags --long 2>/dev/null); then
    printf '%s' "$_d" | sed -E 's/^(v[0-9.]+)-unsloth\.[0-9]+-([0-9]+)-g([0-9a-f]+)/\1.r\2.g\3/'
  else
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$srcdir/audio.cpp"
  export HIP_PATH=/opt/rocm
  export ROCM_PATH=/opt/rocm
  export HIP_PLATFORM=amd
  export HIP_DEVICE_LIB_PATH=/opt/rocm/lib/llvm/amdgcn/bitcode

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=/opt/rocm/llvm/bin/clang \
    -DCMAKE_CXX_COMPILER=/opt/rocm/llvm/bin/clang++ \
    -DCMAKE_CXX_FLAGS="-I/opt/rocm/include" \
    -DENGINE_ENABLE_HIP=ON \
    -DENGINE_ENABLE_CUDA=OFF \
    -DGGML_HIP_HIPBLASLT=OFF \
    -DAUDIOCPP_BUILD_C_API=OFF \
    -DAUDIOCPP_STATIC_ESPEAK=OFF \
    -DAUDIOCPP_MODEL_SET=core \
    "-DCMAKE_INSTALL_RPATH=\$ORIGIN"
  cmake --build build
}

package() {
  cd "$srcdir/audio.cpp"
  local _dest="$pkgdir/usr/lib/unsloth/audio.cpp"
  install -dm755 "$_dest/bin"
  install -Dm755 build/bin/audiocpp_server "$_dest/bin/audiocpp_server"
  install -Dm755 build/bin/audiocpp_cli "$_dest/bin/audiocpp_cli" 2>/dev/null || true
  local so
  for so in build/bin/*.so*; do
    [[ -e "$so" ]] && install -Dm755 "$so" "$_dest/bin/${so##*/}"
  done
  find "$_dest/bin" -maxdepth 1 -type f \( -name '*.so*' -o -perm -u+x \) \
    -exec patchelf --force-rpath --set-rpath '$ORIGIN:/opt/rocm/lib' {} + 2>/dev/null || true
  ln -s bin/audiocpp_server "$_dest/audiocpp_server"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package provides Unsloth's audio.cpp fork with the ROCm/HIP backend
(host-native GPU target). Point Studio at it with:
  UNSLOTH_AUDIO_CPP_PATH=/usr/lib/unsloth/audio.cpp
EOF
}
