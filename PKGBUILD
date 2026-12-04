# Maintainer: lucas007 <lucaszhou007@163.com>

# FastLLM is a local LLM inference engine with a C++ core (no PyTorch).
# Upstream keeps its working ROCm/HIP build on the `rocm` branch — the
# release tag's USE_ROCM path is incomplete (missing hipify header mappings
# and kernel sources). We therefore pin a rocm-branch commit, and derive
# pkgver from the latest upstream release tag (v1.9.2) plus the commit
# revision/count so the version stays comparable across releases.
# lilac advances _commit on new rocm-branch commits (see lilac.yaml).
pkgname=fastllm-rocm-git
_commit=b71261900380cf32a797b9c6b4acabd297c04c65
pkgver=1.9.2.r5988.gb712619
pkgrel=1
pkgdesc='FastLLM inference engine (CLI + quant tools), gfx90a ROCm/HIP build'
arch=('x86_64')
url='https://github.com/ztxz16/fastllm'
license=('Apache-2.0')
depends=(
  'rocm-hip-sdk'
  'numactl'
  'gcc-libs'
  'glibc'
)
makedepends=('git' 'cmake' 'ninja' 'python' 'gcc' 'patchelf')
# LTO across the HIP + C++ objects produces unresolved symbols with ROCm clang.
options=('strip' 'docs' '!libtool' '!staticlibs' 'emptydirs' 'zipman' 'purge' '!debug' '!lto')
source=(
  "fastllm::git+https://github.com/ztxz16/fastllm.git#commit=$_commit"
  'avx512bf16-no-vectorize.patch'
)
sha512sums=('SKIP'
            '77688f7b300734c1eb15902dda1236d911bce242a77b4058e849f1e0b2859b351f7ff0fd4757d98e9a393f990ddf5fffe4a3f1f55d597ea04021c0b0ba46a2c0')

pkgver() {
  cd "$srcdir/fastllm"
  # Full clone: count commits on the pinned rocm-branch commit (shared with
  # upstream mainline). Base version is the latest release tag, v1.9.2.
  printf '1.9.2.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/fastllm"
  # Upstream compiles src/devices/cpu/avx512bf16.cpp with -mavx512bf16 even
  # on CPUs without that feature; GCC auto-vectorizes a static initializer
  # into AVX512BF16 instructions, causing SIGILL at process startup (before
  # the runtime CPU-feature gate can skip it). Disable tree vectorization
  # for that one translation unit — the handwritten AVX512 kernels stay.
  git apply "$srcdir/avx512bf16-no-vectorize.patch"
}

build() {
  cd "$srcdir/fastllm"
  export ROCM_PATH=/opt/rocm
  export HIP_ROOT_DIR=/opt/rocm
  cmake -S . -B build -G Ninja \
    -DUSE_ROCM=ON -DUSE_CUDA=OFF -DUSE_NUMAS=ON \
    -DPY_API=OFF -DUNIT_TEST=OFF \
    -DROCM_ARCH=gfx90a \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DCMAKE_PREFIX_PATH=/opt/rocm \
    -DCMAKE_CXX_COMPILER=/usr/bin/g++ \
    -DCMAKE_HIP_COMPILER=/opt/rocm/llvm/bin/clang++
  cmake --build build --target main quant --parallel "$(nproc)"
}

check() {
  cd "$srcdir/fastllm"
  # Host-only smoke test: verifies CPU feature dispatch and CLI startup.
  # Full GPU inference requires model weights and is not part of packaging.
  # Save output to a file first: piping straight into grep -q can SIGPIPE
  # the binary in minimal build environments.
  ./build/main --help > "$srcdir/fastllm-help.txt" 2>&1
  grep -q '^Usage:' "$srcdir/fastllm-help.txt"
}

package() {
  cd "$srcdir/fastllm"
  install -Dm755 build/main "$pkgdir/usr/bin/fastllm"
  install -Dm755 build/quant "$pkgdir/usr/bin/fastllm-quant"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

  # ROCm clang bakes its resource-dir into RUNPATH; libraries resolve from
  # /opt/rocm/lib (ld.so.conf.d), so drop it to satisfy namcap.
  patchelf --remove-rpath "$pkgdir/usr/bin/fastllm" "$pkgdir/usr/bin/fastllm-quant"
}
