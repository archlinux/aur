# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth's llama.cpp fork, built from source for the ROCm python stack.
# The source is the pinned upstream tag tarball (GitHub archive), not a git
# clone: same tree, but no history download and real checksums.
# Installed under /usr/lib/unsloth/llama.cpp so Studio can find it via
# UNSLOTH_LLAMA_CPP_PATH without ever overwriting the AUR-managed files.
# GPU architecture is NOT pinned: HIP/clang selects the build host's native
# target at compile time, so the package follows whatever ROCm stack is
# installed (no gfx90a-specific hardcoding).

pkgname=unsloth-llama.cpp-rocm-git
pkgver=b13683.mix.249bb36
_commit='b13683-mix-249bb36'
pkgrel=1
# ROCm install prefix. rocm-core exports ROCM_PATH in /etc/profile.d/rocm.sh;
# honor it and fall back to Arch's standard prefix. Every ROCm path below is
# derived from this so the package builds on any ROCm layout -- nothing is
# tied to the build machine. GPU targets are NOT pinned: HIP's amdgpu-arch
# detects the native GPU at makepkg time, so each user builds for their card.
: "${ROCM_PATH:=/opt/rocm}"
export ROCM_PATH
pkgdesc="Unsloth's llama.cpp fork with ROCm/HIP backend (host-native GPU target) - llama-server, quantize and ggml libraries"
arch=('x86_64')
url='https://github.com/unslothai/llama.cpp'
license=('MIT')
provides=('unsloth-llama.cpp')
conflicts=('unsloth-llama.cpp')
# Both packages install the same tree under /usr/lib/unsloth/llama.cpp, so
# they can never coexist. replaces makes the swap a single prompt: installing
# this one while -bin is present asks to replace it (and vice versa).
replaces=('unsloth-llama.cpp-rocm-bin')
depends=(
  'glibc'
  'libgcc'
  'libstdc++'
  'hip-runtime-amd'
  'rocblas'
  'hipblas'
  'hipblaslt'
  'python'
)
makedepends=(
  # git is needed at configure time: LLAMA_BUILD_BORINGSSL=ON pulls the
  # BoringSSL sources via CMake FetchContent (a git clone).
  'git' 'cmake' 'ninja' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt'
  'python' 'patch' 'patchelf'
)
source=("llama.cpp-$_commit.tar.gz::https://github.com/unslothai/llama.cpp/archive/refs/tags/$_commit.tar.gz")
sha256sums=('aff6e873594f9ddff5a2eeb18153340fa489de24aae412c27681021242d902b0')

build() {
  cd "$srcdir/llama.cpp-$_commit"
  export HIP_PATH="$ROCM_PATH"
  export HIP_PLATFORM=amd
  # Pass the prefix explicitly to the HIP/compiler checks: the clang++
  # symlink that CMake canonicalizes may not have rocm.cfg beside it, and
  # the device-lib subdir differs between the official rocm-device-libs
  # ($ROCM_PATH/amdgcn/bitcode) and vendor stacks. --rocm-path resolves both.
  _rocm_flags="--rocm-path=$ROCM_PATH"

  # The server links llama-ui unconditionally, but the prebuilt UI asset
  # fetch from the HF bucket fails validation (the "latest" archive lacks
  # the expected SPA files), so build with an empty embedded UI. Studio
  # serves its own frontend and never uses the embedded one.
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER="$ROCM_PATH/llvm/bin/clang" \
    -DCMAKE_CXX_COMPILER="$ROCM_PATH/llvm/bin/clang++" \
    -DCMAKE_CXX_FLAGS="-I$ROCM_PATH/include $_rocm_flags" \
    -DCMAKE_HIP_FLAGS="$_rocm_flags" \
    -DGGML_HIP=ON \
    -DBUILD_SHARED_LIBS=ON \
    -DLLAMA_BUILD_TESTS=OFF \
    -DLLAMA_BUILD_EXAMPLES=OFF \
    -DLLAMA_BUILD_SERVER=ON \
    -DLLAMA_BUILD_BORINGSSL=ON \
    -DLLAMA_BUILD_UI=OFF \
    -DLLAMA_USE_PREBUILT_UI=OFF \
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
  cd "$srcdir/llama.cpp-$_commit"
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
    -exec patchelf --force-rpath --set-rpath "\$ORIGIN:$ROCM_PATH/lib" {} + 2>/dev/null || true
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

  # Unsloth Studio prefers the UNSLOTH_PREBUILT_INFO.json marker's release_tag
  # for the version display (e.g. "b13171-mix-fb9792b"); without a marker it
  # falls back to `llama-server --version`, which reports only "b13171" and
  # drops the -mix-<sha> suffix that identifies the actual build. Write a
  # minimal marker with the full release identity derived from $_commit so the
  # Engine list shows the exact installed build. No ".unsloth-studio-owned"
  # marker and update checks stay disabled (see unsloth-studio.env), so Studio
  # never self-updates over AUR-managed files.
  python - "$_dest" "$_commit" <<'PY'
import json, pathlib, sys
root = pathlib.Path(sys.argv[1])
full = sys.argv[2]                       # e.g. b13171-mix-fb9792b
base = full.split("-mix-", 1)[0]         # e.g. b13171
marker = {
    "requested_tag": "latest",
    "tag": base,
    "release_tag": full,
    "published_repo": "unslothai/llama.cpp",
    "backend": "rocm",
    "backend_request": "auto",
    "source": "aur",
}
(root / "UNSLOTH_PREBUILT_INFO.json").write_text(
    json.dumps(marker, indent=2), encoding="utf-8"
)
PY

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package provides Unsloth's llama.cpp fork built with the ROCm/HIP
backend (native GPU target of the build host). Point Studio at it with:
  UNSLOTH_LLAMA_CPP_PATH=/usr/lib/unsloth/llama.cpp
EOF
}
