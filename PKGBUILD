# Maintainer: graysky <graysky AT proton DOT me>
# Contributor: y0sif <https://github.com/y0sif>

# Backends to build: any of cpu, cuda, vulkan (default: all three).
# Only the matching packages and their makedepends are pulled in, e.g.
#   _backends=vulkan makepkg -si         -> whisrs-vulkan only
#   _backends="cpu cuda" makepkg -s      -> whisrs and whisrs-cuda
: "${_backends:=cpu cuda vulkan}"
_want() { [[ " $_backends " == *" $1 "* ]]; }

# CUDA device architectures. 120a-real is Blackwell (RTX 50-series); add more
# entries, e.g. "86-real;89-real;120a-real", to cover other cards. Leave empty
# and ggml picks "native", which needs an NVIDIA card visible to nvcc while
# building. CUDA 13 dropped Maxwell/Pascal/Volta, so sm_50/60/61/70 are gone.
_cuda_arch=

pkgbase=whisrs
pkgname=()
makedepends=(cargo clang cmake)
_want cpu && pkgname+=(whisrs)
_want cuda && pkgname+=(whisrs-cuda) && makedepends+=(cuda)
_want vulkan && pkgname+=(whisrs-vulkan) && makedepends+=(vulkan-headers vulkan-icd-loader shaderc spirv-headers)
pkgver=0.3.1
pkgrel=1
pkgdesc='Linux-first voice-to-text dictation tool, written in Rust'
arch=(x86_64)
url='https://github.com/y0sif/whisrs'
license=(MIT)
depends=(alsa-lib libgcc libstdc++ libxkbcommon)
options=('!lto')
source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
)
sha256sums=('9afcaff281988b514dea7b03af13388f4cb1d823aee265ffb49bd84b2ac25729')

prepare() {
  cd $pkgbase-$pkgver

  export RUSTUP_TOOLCHAIN=stable
  # Keep crates in srcdir so the edit below stays out of ~/.cargo.
  export CARGO_HOME="$srcdir/cargo-home"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"

  # whisper.cpp's set_rows shaders include rte.glsl twice, which shaderc 2026.5
  # rejects. The shader generator drops them without failing, so the vulkan
  # build only breaks at link time. Add the missing include guard.
  local rte=("$CARGO_HOME"/registry/src/*/whisper-rs-sys-*/whisper.cpp/ggml/src/ggml-vulkan/vulkan-shaders/rte.glsl)
  grep -q GGML_RTE_GLSL "${rte[@]}" ||
    sed -i -e '1i #ifndef GGML_RTE_GLSL\n#define GGML_RTE_GLSL' -e '$a #endif' "${rte[@]}"
}

_cuda_env() {
  # makepkg doesn't source profile.d, so nvcc and the host compiler cuda pins
  # (NVCC_CCBIN) aren't visible without this.
  # cuda.sh calls append_path, which only /etc/profile defines.
  append_path() { [[ ":$PATH:" == *":$1:"* ]] || PATH="${PATH:+$PATH:}$1"; }
  [[ -r /etc/profile.d/cuda.sh ]] && source /etc/profile.d/cuda.sh
  unset -f append_path
  export CUDA_PATH=/opt/cuda
  export PATH="/opt/cuda/bin:$PATH"
  # whisper-rs-sys forwards CMAKE_* env vars to cmake.
  if [[ -n ${_cuda_arch} ]]; then
    export CMAKE_CUDA_ARCHITECTURES="${_cuda_arch}"
  fi
  # makepkg's CFLAGS/CXXFLAGS never reach nvcc's host compiler, so the .cu
  # host code needs its hardening here. This replaces whisper-rs-sys's own
  # value, so -fPIC must stay. No commas inside a flag: -Xcompiler splits on them.
  export CMAKE_CUDA_FLAGS="-Xcompiler=-fPIC,-fstack-protector-strong,-fstack-clash-protection,-fcf-protection,-U_FORTIFY_SOURCE,-D_FORTIFY_SOURCE=3"

  # transcribe-cpp-sys ignores CMAKE_* env vars; it takes TRANSCRIBE_CMAKE_ARGS.
  TRANSCRIBE_CMAKE_ARGS="-DCMAKE_CUDA_FLAGS=$CMAKE_CUDA_FLAGS"
  if [[ -n ${_cuda_arch} ]]; then
    TRANSCRIBE_CMAKE_ARGS+=" -DCMAKE_CUDA_ARCHITECTURES=${_cuda_arch}"
  fi
  export TRANSCRIBE_CMAKE_ARGS
  # Its static link manifest omits the CUDA libs ggml-cuda needs, so
  # whisrs-engine fails to link without these.
  export RUSTFLAGS="$RUSTFLAGS -Clink-arg=-L/opt/cuda/lib64 -Clink-arg=-L/opt/cuda/lib64/stubs -Clink-arg=-lcudart -Clink-arg=-lcublas -Clink-arg=-lcublasLt -Clink-arg=-lcuda"
}

build() {
  cd $pkgbase-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_HOME="$srcdir/cargo-home"

  # One target dir per flavor: the GPU backend is a compile-time feature of
  # the bundled whisper.cpp, so each needs its own build of it.
  if _want cpu; then
    CARGO_TARGET_DIR=target-cpu cargo build --frozen --release
  fi
  if _want cuda; then
    (_cuda_env; CARGO_TARGET_DIR=target-cuda cargo build --frozen --release --features cuda)
  fi
  if _want vulkan; then
    CARGO_TARGET_DIR=target-vulkan cargo build --frozen --release --features vulkan
  fi
}

_package() {
  cd $pkgbase-$pkgver

  install -Dm755 target-$1/release/whisrs "$pkgdir/usr/bin/whisrs"
  install -Dm755 target-$1/release/whisrsd "$pkgdir/usr/bin/whisrsd"
  install -Dm755 target-$1/release/whisrs-engine "$pkgdir/usr/bin/whisrs-engine"

  install -Dm644 contrib/whisrs.1 "$pkgdir/usr/share/man/man1/whisrs.1"
  install -Dm644 contrib/whisrsd.1 "$pkgdir/usr/share/man/man1/whisrsd.1"

  install -Dm644 contrib/70-whisrs.rules "$pkgdir/usr/lib/udev/rules.d/70-whisrs.rules"
  install -Dm644 contrib/whisrs.service "$pkgdir/usr/lib/systemd/user/whisrs.service"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_whisrs() {
  pkgdesc+=' (CPU)'
  conflicts=('whisrs-git')
  _package cpu
}

package_whisrs-cuda() {
  pkgdesc+=' (NVIDIA CUDA)'
  depends+=('cuda' 'nvidia-utils')
  provides=('whisrs')
  conflicts=('whisrs' 'whisrs-git')
  _package cuda
}

package_whisrs-vulkan() {
  pkgdesc+=' (Vulkan)'
  depends+=('vulkan-icd-loader' 'vulkan-driver')
  provides=('whisrs')
  conflicts=('whisrs' 'whisrs-git')
  _package vulkan
}
