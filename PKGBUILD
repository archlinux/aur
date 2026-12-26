# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth's whisper.cpp fork, built from source with its own bundled ggml
# (full build, no runtime dependency on the llama.cpp package) and ROCm/HIP
# backend. GPU target is the build host's native architecture (no pinning).
# The source is the pinned upstream tag tarball (GitHub archive), not a git
# clone: same tree as the tag, but no history download and real checksums.
# (The release "source" asset is not used: it can be generated from a
# different commit than the tag, e.g. audio.cpp's asset vendored a newer ggml
# requiring hipcub while the tag tree did not.)
# Installed under /usr/lib/unsloth/whisper.cpp so Studio can find it via
# UNSLOTH_WHISPER_CPP_PATH.

pkgname=unsloth-whisper.cpp-rocm-git
pkgver=v1.9.6.unsloth.24
_commit='v1.9.6-unsloth.24'
pkgrel=1
# ROCm install prefix. rocm-core exports ROCM_PATH (/etc/profile.d/rocm.sh);
# honor it, fall back to Arch's standard prefix. All ROCm paths derive from
# it so this builds on any ROCm layout -- nothing is machine-specific. GPU
# targets are NOT pinned: HIP's amdgpu-arch detects the native GPU at
# makepkg time, so each user builds for their own card.
: "${ROCM_PATH:=/opt/rocm}"
export ROCM_PATH
pkgdesc="Unsloth's whisper.cpp fork with ROCm/HIP backend (host-native GPU target, full bundled ggml)"
arch=('x86_64')
url='https://github.com/unslothai/whisper.cpp'
license=('MIT')
provides=('unsloth-whisper.cpp')
conflicts=('unsloth-whisper.cpp')
depends=('glibc' 'libgcc' 'libstdc++' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt')
makedepends=('cmake' 'ninja' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt' 'patchelf')
source=("whisper.cpp-$_commit.tar.gz::https://github.com/unslothai/whisper.cpp/archive/refs/tags/$_commit.tar.gz")
sha256sums=('303c8e2299ca399b14964d63dece1c5d802c40eaa2726ad6c8b222c88e1f47d1')

build() {
  cd "$srcdir/whisper.cpp-${_commit#v}"
  export HIP_PATH="$ROCM_PATH"
  export HIP_PLATFORM=amd
  # Pass the prefix explicitly to the HIP/compiler checks: the clang++ symlink
  # CMake canonicalizes may not have rocm.cfg beside it, and the device-lib
  # subdir differs between rocm-device-libs ($ROCM_PATH/amdgcn/bitcode) and
  # vendor stacks. --rocm-path resolves both without hardcoding either.
  _rocm_flags="--rocm-path=$ROCM_PATH"

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER="$ROCM_PATH/llvm/bin/clang" \
    -DCMAKE_CXX_COMPILER="$ROCM_PATH/llvm/bin/clang++" \
    -DCMAKE_CXX_FLAGS="-I$ROCM_PATH/include $_rocm_flags" \
    -DCMAKE_HIP_FLAGS="$_rocm_flags" \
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
  cd "$srcdir/whisper.cpp-${_commit#v}"
  local _dest="$pkgdir/usr/lib/unsloth/whisper.cpp"
  install -dm755 "$_dest/build/bin"
  install -Dm755 build/bin/whisper-server "$_dest/build/bin/whisper-server"
  install -Dm755 build/bin/whisper-cli "$_dest/build/bin/whisper-cli" 2>/dev/null || true
  local so
  for so in build/bin/*.so*; do
    [[ -e "$so" ]] && install -Dm755 "$so" "$_dest/build/bin/${so##*/}"
  done
  find "$_dest/build/bin" -maxdepth 1 -type f \( -name '*.so*' -o -perm -u+x \) \
    -exec patchelf --force-rpath --set-rpath "\$ORIGIN:$ROCM_PATH/lib" {} + 2>/dev/null || true
  ln -s build/bin/whisper-server "$_dest/whisper-server"

  # Unsloth Studio decides whether whisper.cpp is installed from the
  # UNSLOTH_WHISPER_PREBUILT_INFO.json marker (there is no --version fallback
  # for whisper-server). Without it the engine list shows "Not installed" even
  # though the binary is present and discoverable via UNSLOTH_WHISPER_CPP_PATH.
  # Write a minimal marker so Studio reports the installed version. We
  # deliberately omit ".unsloth-studio-owned" and keep update checks disabled
  # (see unsloth-studio.env), so Studio never self-updates over AUR files.
  python - "$_dest" "$pkgver" <<'PY'
import hashlib, json, pathlib, sys
root = pathlib.Path(sys.argv[1])
ver = sys.argv[2]
tag = ver if ver.startswith("v") else "v" + ver
server = root / "build/bin/whisper-server"
marker = {
    "schema_version": 1,
    "component": "whisper.cpp",
    "published_repo": "unslothai/whisper.cpp",
    "release_tag": tag,
    "backend": "rocm",
    "install_kind": "full",
    "server_relpath": "build/bin/whisper-server",
    "server_sha256": hashlib.sha256(server.read_bytes()).hexdigest() if server.is_file() else None,
    "source": "aur",
}
(root / "UNSLOTH_WHISPER_PREBUILT_INFO.json").write_text(
    json.dumps(marker, indent=2), encoding="utf-8"
)
PY

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package provides Unsloth's whisper.cpp fork with its own bundled ggml
(full build) and a ROCm/HIP backend (host-native GPU target). Point Studio at it with:
  UNSLOTH_WHISPER_CPP_PATH=/usr/lib/unsloth/whisper.cpp
EOF
}
