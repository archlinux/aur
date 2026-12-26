# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth's audio.cpp fork, built from source with the ROCm/HIP backend.
# GPU target is the build host's native architecture (no pinning).
# The source is the pinned upstream tag tarball (GitHub archive), not a git
# clone: same tree as the tag, but no history download and real checksums.
# (The release "source" asset is not used: it is generated from a different
# commit than the tag -- its vendored ggml is newer and needs hipcub.)
# eSpeak-ng is linked dynamically from the system package to avoid
# the GPL combination obligations of the vendored static build.
# Installed under /usr/lib/unsloth/audio.cpp so Studio can find it via
# UNSLOTH_AUDIO_CPP_PATH.

pkgname=unsloth-audio.cpp-rocm-git
pkgver=v0.9.9.unsloth.2
_commit='v0.9.9-unsloth.2'
pkgrel=2
# ROCm install prefix. rocm-core exports ROCM_PATH (/etc/profile.d/rocm.sh);
# honor it, fall back to Arch's standard prefix. All ROCm paths derive from
# it so this builds on any ROCm layout -- nothing is machine-specific. GPU
# targets are NOT pinned: HIP's amdgpu-arch detects the native GPU at
# makepkg time, so each user builds for their own card.
: "${ROCM_PATH:=/opt/rocm}"
export ROCM_PATH
pkgdesc="Unsloth's audio.cpp fork with ROCm/HIP backend (host-native GPU target) - audiocpp_server"
arch=('x86_64')
url='https://github.com/unslothai/audio.cpp'
license=('Apache-2.0')
provides=('unsloth-audio.cpp')
conflicts=('unsloth-audio.cpp')
depends=(
  'glibc' 'libgcc' 'libstdc++' 'hip-runtime-amd' 'rocblas' 'hipblas' 'hipblaslt'
  'espeak-ng'
)
makedepends=(
  'cmake' 'ninja' 'gcc>=13' 'hip-runtime-amd' 'rocblas' 'hipblas'
  'hipblaslt' 'espeak-ng' 'patchelf'
)
source=("audio.cpp-$_commit.tar.gz::https://github.com/unslothai/audio.cpp/archive/refs/tags/$_commit.tar.gz")
sha256sums=('bba57338b494783f2ff77848e1175c851b07fc1fab73afc3233cfcb225a1d084')

build() {
  cd "$srcdir/audio.cpp-${_commit#v}"
  export HIP_PATH="$ROCM_PATH"
  export HIP_PLATFORM=amd
  # ROCM_PATH is resolved at the top of this PKGBUILD from the ROCm-core
  # profile (with an Arch-standard fallback); --rocm-path lets both the
  # official and vendor device-lib layouts work without hardcoding either.
  _rocm_flags="--rocm-path=$ROCM_PATH"

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER="$ROCM_PATH/llvm/bin/clang" \
    -DCMAKE_CXX_COMPILER="$ROCM_PATH/llvm/bin/clang++" \
    -DCMAKE_CXX_FLAGS="-I$ROCM_PATH/include $_rocm_flags" \
    -DCMAKE_HIP_FLAGS="$_rocm_flags" \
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
  cd "$srcdir/audio.cpp-${_commit#v}"
  local _dest="$pkgdir/usr/lib/unsloth/audio.cpp"
  install -dm755 "$_dest/bin"
  install -Dm755 build/bin/audiocpp_server "$_dest/bin/audiocpp_server"
  install -Dm755 build/bin/audiocpp_cli "$_dest/bin/audiocpp_cli" 2>/dev/null || true
  local so
  for so in build/bin/*.so*; do
    [[ -e "$so" ]] && install -Dm755 "$so" "$_dest/bin/${so##*/}"
  done
  find "$_dest/bin" -maxdepth 1 -type f \( -name '*.so*' -o -perm -u+x \) \
    -exec patchelf --force-rpath --set-rpath "\$ORIGIN:$ROCM_PATH/lib" {} + 2>/dev/null || true
  ln -s bin/audiocpp_server "$_dest/audiocpp_server"

  # Unsloth Studio decides whether audio.cpp is installed from the
  # UNSLOTH_AUDIO_CPP_PREBUILT_INFO.json install record (there is no --version
  # fallback for audiocpp_server in the version display). Without it the engine
  # list shows "Not installed" even though the binary is present and
  # discoverable via UNSLOTH_AUDIO_CPP_PATH. Write a minimal record so Studio
  # reports the installed version and the correct ROCm/HIP launch backend.
  # No ".unsloth-studio-owned" marker and update checks stay disabled (see
  # unsloth-studio.env), so Studio never self-updates over AUR-managed files.
  python - "$_dest" "$pkgver" <<'PY'
import hashlib, json, pathlib, sys
root = pathlib.Path(sys.argv[1])
ver = sys.argv[2]
tag = ver if ver.startswith("v") else "v" + ver
server = root / "bin/audiocpp_server"
record = {
    "schema_version": 1,
    "component": "audio.cpp",
    "published_repo": "unslothai/audio.cpp",
    "release_tag": tag,
    "backend": "hip",
    "accelerator": "rocm",
    "server_relpath": "bin/audiocpp_server",
    "server_sha256": hashlib.sha256(server.read_bytes()).hexdigest() if server.is_file() else None,
    "source": "aur",
}
(root / "UNSLOTH_AUDIO_CPP_PREBUILT_INFO.json").write_text(
    json.dumps(record, indent=2), encoding="utf-8"
)
PY

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package provides Unsloth's audio.cpp fork with the ROCm/HIP backend
(host-native GPU target). Point Studio at it with:
  UNSLOTH_AUDIO_CPP_PATH=/usr/lib/unsloth/audio.cpp
EOF
}
