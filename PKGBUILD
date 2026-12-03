# Maintainer: lucas007 <lucaszhou007@163.com>

# Strata (Niko1221/Strata) inference engine built for AMD Instinct MI210
# (gfx90a, Wave64) with the experimental M1 HIP patch from
# wujian47/strata-gfx90a — the repo this package tracks. Both sources are
# pinned to commits: the patch only applies to the engine revision it was
# written against, so _engine_commit must never move automatically; lilac
# advances _patch_commit when the patch repo updates (see lilac.yaml).
# Real MI210 model inference remains unvalidated upstream (VALIDATION.md);
# see strata-gfx90a-usage.md shipped with the package.
pkgname=strata-rocm-gfx90a-git
_engine_commit=3142b66b96e9c0e775e30f620b11b191a1427c2a
_patch_commit=255163519413a29ca7a4f372d71e5112e490adef
pkgver=0.2.17.r3.3142b66b9
pkgrel=1
pkgdesc='Strata inference engine (OpenAI/Anthropic-compatible API), experimental gfx90a (MI210) HIP build'
arch=('x86_64')
url='https://github.com/wujian47/strata-gfx90a'
license=('MIT')
depends=(
  # The engine links hip::host and roc::hipblas. rocm-hip-runtime also
  # pulls the HSA language runtime the HIP device layer needs. The AUR
  # rocm-gfx90a-bin stack Provides these names, so either ROCm install
  # satisfies them.
  'rocm-hip-runtime'
  'hipblas'
  'glibc'
  'gcc-libs'
)
makedepends=('cmake' 'ninja' 'git' 'patchelf')
source=(
  "strata-engine::git+https://github.com/Niko1221/Strata.git#commit=$_engine_commit"
  "strata-gfx90a::git+https://github.com/wujian47/strata-gfx90a.git#commit=$_patch_commit"
  'strata-gcc16-noinline.patch'
  'strata-gfx90a-usage.md'
)
sha512sums=('SKIP'
            'SKIP'
            '60616148308fbee1dfa19c9c2fb81733c556dbaa0873896e9a0d23797a78ca98d41de84a7a91c44b2eff5c2b1189d6ac955ab95a8b33e9d634bcda7186939425'
            '7537eca9d2a939e39293886625170a6fad2a7dc8b0d34e532d5927301648c214e5f7badf511c138e79499eea3708a4e497c26c30de6f34ff7b3ed8739a193e42')

pkgver() {
  cd "$srcdir/strata-engine"
  # Tag-based describe of the pinned engine commit: vX.Y.Z-N-g<sha>.
  git describe --tags --long | sed 's/^v//;s/-\([0-9]*\)-g/.r\1./'
}

prepare() {
  # The patch repo pins its own integrity: verify SHA256SUMS, then apply.
  (
    cd "$srcdir/strata-gfx90a"
    sha256sum -c SHA256SUMS
  )
  cd "$srcdir/strata-engine"
  git apply "$srcdir/strata-gfx90a/patches/strata-0.1.63-gfx90a-m1.patch"
  # Arch-only compat: HIP's host_defines.h leaves __noinline__ defined as a
  # macro, and GCC 16's libstdc++ <format> spells [[__gnu__::__noinline__]],
  # which then fails to parse (upstream CI used GCC 13). See the patch.
  git apply "$srcdir/strata-gcc16-noinline.patch"
}

build() {
  cd "$srcdir/strata-engine/engine"
  # hip-gfx90a-tests inherits the M1 engine config (STRATA_HIP_GFX90A=ON,
  # HIP arch gfx90a, portable AVX2 CPU baseline) and adds the host-only
  # device policy test used by check(). Only the engine targets plus that
  # test are compiled here; the GPU parity targets need a real MI210 and
  # are validated separately (see strata-gfx90a-usage.md).
  cmake --preset hip-gfx90a-tests \
    -DCMAKE_C_COMPILER=/opt/rocm/llvm/bin/clang \
    -DCMAKE_CXX_COMPILER=/opt/rocm/llvm/bin/clang++ \
    -DCMAKE_HIP_COMPILER=/opt/rocm/llvm/bin/clang++ \
    -DCMAKE_HIP_COMPILER_ROCM_ROOT=/opt/rocm \
    -DCMAKE_PREFIX_PATH=/opt/rocm
  cmake --build --preset hip-gfx90a-tests --target strata strata-device hip_device_policy_test
}

check() {
  cd "$srcdir/strata-engine/engine"
  # Host-only policy test — the same one the patch repo's CI runs without
  # a GPU. GPU parity tests need real hardware and are not part of the
  # package build.
  ./build/hip-gfx90a-tests/hip_device_policy_test
}

package() {
  cd "$srcdir/strata-engine/engine"
  install -Dm755 build/hip-gfx90a-tests/strata "$pkgdir/usr/bin/strata"
  install -Dm755 build/hip-gfx90a-tests/strata-device "$pkgdir/usr/bin/strata-device"

  # Upstream MIT license.
  install -Dm644 "$srcdir/strata-engine/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # gfx90a usage notes plus the patch repo's README and validation record.
  install -Dm644 "$srcdir/strata-gfx90a-usage.md" \
    "$pkgdir/usr/share/doc/$pkgname/strata-gfx90a-usage.md"
  install -Dm644 "$srcdir/strata-gfx90a/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/strata-gfx90a/VALIDATION.md" \
    "$pkgdir/usr/share/doc/$pkgname/VALIDATION.md"

  # The ROCm clang driver bakes its resource-dir RUNPATH into the binaries.
  # Nothing resolves from those paths: real dependencies come from
  # /opt/rocm/lib (registered in ld.so.conf by both official rocm-core and
  # AUR rocm-gfx90a-bin) or from the ROCm libraries' own RUNPATHs. Drop it
  # so namcap's insecure-RUNPATH error does not fire.
  patchelf --remove-rpath "$pkgdir/usr/bin/strata" "$pkgdir/usr/bin/strata-device"
}
