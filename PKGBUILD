# Maintainer: lucas007 <lucaszhou007@163.com>

# Hanzo AI engine (hanzoai/engine) is a native (Rust) multimodal LLM inference
# server with an OpenAI/Anthropic-compatible API and built-in web UI. The
# upstream `rocm` feature compiles hanzo-rocm-kernels with hipcc and links
# rocBLAS; this package builds the `hanzo-cli` binary (`hanzo-engine`) for the
# local gfx90a target (MI210) tracked by this umbrella's ROCm stack.
#
# Dependencies use Arch virtual-package names (`rocm-hip`, `rocblas`,
# `hipblas`, `rocm-device-libs`) so either the official extra/rocm stack or the
# local AUR `rocm-gfx90a-bin` (which Provides all of them) can satisfy the
# runtime. ROCm kernel compilation needs the HIP toolchain + device libs at
# build time, so they live in makedepends too.
#
# `openssl` is built vendored in the workspace (Cargo.toml) so no system
# OpenSSL is linked; `rustls` (reqwest/hf-hub) is used for HTTPS.
pkgname=engine-rocm-git
_commit=b23d0dad23dd67684c9a6cceaed16acaa423fad1
pkgver=1.7.121.r195.gb23d0da
pkgrel=1
pkgdesc='Hanzo AI engine — native multimodal LLM inference server (ROCm/HIP, gfx90a build)'
arch=('x86_64')
url='https://github.com/hanzoai/engine'
license=('MIT')
depends=(
  # Virtual ROCm runtime names. Both official extra/rocm-* and the local
  # rocm-gfx90a-bin AUR package Provide these, so either install works.
  'rocm-hip-runtime'
  'rocblas'
  'hipblas'
  'rocrand'
  # Standard system libs the Rust binary links against.
  'libgcc'
  'libstdc++'
  'glibc'
)
makedepends=(
  'git'
  'cargo'
  # bindgen (hanzo-rocm build script) loads libclang at build time.
  'clang-libs'
  # HIP toolchain + device libs needed to compile hanzo-rocm-kernels.
  'rocm-hip-sdk'
  'rocm-device-libs'
)
optdepends=(
  'ffmpeg: audio/video input decoding'
)
# Rust builds already optimized; skip separate strip pass to preserve symbols
# for backtraces, and disable LTO (release profile already tuned upstream).
options=('!lto')
source=(
  "engine::git+https://github.com/hanzoai/engine.git#commit=$_commit"
  'zen-dsl-rocmquant.patch'
  'discovery-rocm-name-clone.patch'
)
sha512sums=('SKIP'
            'SKIP'
            'SKIP')

pkgver() {
  cd "$srcdir/engine"
  # Upstream tags vX.Y.Z on main; describe the pinned commit. Falls back to
  # r<revs>.g<shortsha> if no tag is reachable.
  git describe --long --tags --abbrev=7 2>/dev/null |
    sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/engine"
  # The pinned hanzoai/ml rev (see workspace [patch.crates-io]) adds a
  # QMatMul::RocmQuant variant, but hanzo-engine's zen_dsl.rs match in
  # qmatmul_moe_dims_and_format predates it and only covers QTensor/Tensor/
  # TensorF16 + feature-gated Vulkan/Wgpu arms. Building with --features rocm
  # fails E0004 (non-exhaustive patterns). Add the missing arm.
  git apply "$srcdir/zen-dsl-rocmquant.patch"
  # Upstream discovery.rs (as of main 856ef79..832321b, still unfixed) moves
  # `i.name` out of the closure-captured RocmDeviceInfo and then borrows `i`
  # for short_gcn_arch(), failing E0382 ("borrow of partially moved value").
  # Clone the name instead; semantics unchanged. Remove once upstream fixes it.
  git apply "$srcdir/discovery-rocm-name-clone.patch"
}

build() {
  cd "$srcdir/engine"
  # ROCm HIP kernel build environment. ROCM_GFX_ARCH selects the GPU target;
  # hipcc resolves from /opt/rocm (in PATH via rocm-hip-sdk / rocm-gfx90a-bin).
  export ROCM_PATH=/opt/rocm
  export HIP_PATH=/opt/rocm
  export ROCM_GFX_ARCH=gfx90a
  export PATH="/opt/rocm/bin:/opt/rocm/llvm/bin:$PATH"
  # The workspace patches hanzo-* crates to a specific hanzoai/ml git rev; the
  # pinned Cargo.lock references the crates.io versions of those crates, so
  # --locked would fail once the git patch is applied. Allow the lockfile to
  # update to the patched revisions.
  cargo build --release --features rocm -p hanzo-cli
}

package() {
  cd "$srcdir/engine"
  install -Dm755 target/release/hanzo-engine \
    "$pkgdir/usr/bin/hanzo-engine"
  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
