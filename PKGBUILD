# Maintainer: graysky <graysky AT proton DOT me>
# Contributor: y0sif <https://github.com/y0sif>

# default is to build all three backends, otherwise define your subset: cpu, cuda, vulkan
: "${_backends:=cpu cuda vulkan}"
_want() { [[ " $_backends " == *" $1 "* ]]; }

# CUDA architectures to build, e.g. "120a-real" for RTX 50-series only.
# Empty builds ggml's default set, which is slower but covers most cards.
: "${_cuda_arch:=}"

#_backends=cuda
#_cuda_arch=120a-real
pkgbase=whisrs
pkgname=()
makedepends=(cargo clang cmake)
_want cpu && pkgname+=(whisrs)
_want cuda && pkgname+=(whisrs-cuda) && makedepends+=(cuda)
_want vulkan && pkgname+=(whisrs-vulkan) && makedepends+=(vulkan-headers vulkan-icd-loader shaderc spirv-headers)
pkgver=0.3.2
pkgrel=1
pkgdesc='Linux-first voice-to-text dictation tool, written in Rust'
arch=(x86_64)
url='https://github.com/y0sif/whisrs'
license=(MIT)
depends=(alsa-lib libgcc libstdc++ libxkbcommon)
options=('!lto')
source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
)
sha256sums=('c0f121516099909acdd408743a1c6618e3ca95c3a209ff0e3e83156f4d25c8a1')

prepare() {
  cd $pkgbase-$pkgver

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_HOME="$srcdir/cargo-home"
  cargo fetch --locked --target x86_64-unknown-linux-gnu

  # shaderc 2026.5 rejects double inclusion
  sed -i 's/^#if RTE16$/#if RTE16 \&\& !defined(RTE_GLSL)\n#define RTE_GLSL/' \
    "$CARGO_HOME"/registry/src/*/whisper-rs-sys-*/whisper.cpp/ggml/src/ggml-vulkan/vulkan-shaders/rte.glsl
}

_cuda_env() {
  # sets PATH and NVCC_CCBIN from cuda.sh.
  source /etc/profile

  # whisper-rs-sys reads CMAKE_* from env, transcribe-cpp-sys only reads TRANSCRIBE_CMAKE_ARGS.
  # NCCL is multi-GPU only and never gets linked.
  export TRANSCRIBE_CMAKE_ARGS="-DGGML_CUDA_NCCL=OFF"
  if [[ -n $_cuda_arch ]]; then
    export CMAKE_CUDA_ARCHITECTURES="$_cuda_arch"
    TRANSCRIBE_CMAKE_ARGS+=" -DCMAKE_CUDA_ARCHITECTURES=$_cuda_arch"
  fi

  # transcribe-cpp-sys doesn't emit the CUDA libs whisrs-engine needs.
  export RUSTFLAGS="$RUSTFLAGS -Clink-arg=-Wl,-L/opt/cuda/lib64,-L/opt/cuda/lib64/stubs,-lcudart,-lcublas,-lcublasLt,-lcuda"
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
