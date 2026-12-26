# Maintainer: lucas007 <lucaszhou007@163.com>

# SmoothLLM's Radiance distribution (RakuenSoftware/smooth-radiance), the
# upstream "radiance" inference server packaged as a bare-metal .deb for
# SmoothLLM. This -git package tracks its main branch HEAD, pinned by
# _commit; lilac advances the pin on each upstream push (the _commit diff
# line is what lets the -git package pass the AUR gate).
#
# GPU target: gfx90a (AMD Instinct MI200: MI210/MI250). RAD_GPU_TARGETS is
# pinned and RAD_WITH_HIP=ON, so this package never ships a host-only or
# wrong-arch build. Unlike the upstream Debian build (/opt/radiance + /usr/bin
# symlinks) we install straight to the Arch-standard /usr prefix: binaries in
# /usr/bin, plugin .so and quantisation recipes in /usr/share/radiance, the
# same layout as the existing radiance-cdna2-git AUR package.
#
# Upstream installs LICENSE/NOTICE and the third-party licences itself under
# /usr/share/doc; we only guarantee the Apache-2.0 licence file.
pkgname=smooth-randiance-rocm-git
_commit=1e9214407ef4ec04231a67db350f26c13b1e0d24
pkgver=2.11.0.r1428.g1e92144
pkgrel=3
pkgdesc='C++20/HIP inference server (SmoothLLM radiance distribution) for AMD CDNA2 gfx90a, OpenAI-compatible HTTP API'
arch=('x86_64')
url='https://github.com/RakuenSoftware/smooth-radiance'
license=('Apache-2.0')
depends=(
  'libgcc'
  'libgomp'
  'libstdc++'
  'glibc'
  'ffmpeg'          # libavformat/libavcodec/libavutil/libswscale/libswresample (media parts)
  'openblas'        # libquant links libopenblas.so for GPTQ LAPACK factorisation
  # Abstract virtual packages: any ROCm HIP runtime (e.g. the gfx90a shadow
  # rocm-gfx90a-bin Provides rocm-hip-runtime) and any torch build (the AUR
  # python-pytorch-rocm-* packages Provides python-pytorch). Not pinning a
  # concrete architecture here keeps the package portable across ROCm stacks.
  'rocm-hip-runtime'
  'python'
  'python-huggingface-hub'   # rad-export snapshot_download
  'python-safetensors'       # rad-export safetensors round-trip
  'python-pytorch'            # rad-export torch (abstract: any ROCm torch build)
  'curl'            # hfget.sh / SmoothLLM download helpers
  'jq'              # upstream Debian runtime deps
  'ca-certificates'
)
makedepends=(
  'cmake'
  'ninja'
  'git'
  'patchelf'
  'pkgconf'
  'rocm-hip-sdk'
)
# The upstream radiance AUR packages (and our own CDNA2 fork) install the
# same binaries, CLI tools and data under the same /usr layout; only one may
# be installed at a time.
conflicts=('radiance' 'radiance-inference' 'radiance-inference-git' 'radiance-cdna2-git')
options=('!lto' '!debug')
source=(
  "$pkgname::git+https://github.com/RakuenSoftware/smooth-radiance.git#commit=$_commit"
  'gcc16-noinline.patch'
  'inkling2-format-security.patch'
  'qwenimageeditplus-format-security.patch'
)
sha512sums=('SKIP'
            '315643e5cd77a00ec703a218149b076b769e507b4e915c97bb26c805acd86512998d28df2f03b264b83bddbd57624c52c6113b7ab28daa2c419248914f2a3e1c'
            '2856963354083611b669cfa68898f9c3ec8349cb1066ee91b8bc2ff35138adc11aaf194655af1b610ddfea75abb24ef339e842c45203a1d67cb4946c300b975b'
            'e9bf871091fe6036da7949f1a02ba4a6ddd4127a456fe05aab6735e4fb6d159826e7d128fc9a9d0e04905e22382a4889eb442c00a9b22f4ed69c089f0f528060')

prepare() {
  cd "$srcdir/$pkgname"
  # Arch's GCC 16 libstdc++ <format> spells [[__gnu__::__noinline__]]; HIP's
  # host_defines.h defines __noinline__ as a macro, which breaks that syntax
  # in host TUs that include a HIP header before <chrono>/<format>. The host
  # code never spells __noinline__, so drop the macro after the HIP include.
  patch -N -p1 -i "$srcdir/gcc16-noinline.patch"
  # Arch's CXXFLAGS carry -Werror=format-security; upstream's nm.f(format, ...)
  # helper is called with a runtime string in these two arch plugins. Same
  # fixes as the existing radiance-cdna2-git package.
  patch -N -p1 -i "$srcdir/inkling2-format-security.patch"
  patch -N -p1 -i "$srcdir/qwenimageeditplus-format-security.patch"
}

pkgver() {
  cd "$srcdir/$pkgname"
  # No release pin for the working tree: derive from the CMake project
  # version plus commit count and short hash of the pinned commit.
  local _ver
  _ver=$(sed -n 's/^project(radiance VERSION \([0-9.]*\).*/\1/p' CMakeLists.txt | head -1)
  printf '%s.r%s.g%s' "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/$pkgname"
  # CMake >= 4 does not accept the hipcc wrapper as CMAKE_HIP_COMPILER and
  # cannot find the ROCm root unless hipconfig is on PATH. Derive both from
  # the hipcc that the toolchain package installs (the AUR rocm-gfx90a-bin
  # stack puts it in /opt/rocm/bin, with HIP-enabled clang in lib/llvm/bin).
  local _hipcc _rocm_root _clangxx
  _hipcc=$(command -v hipcc) || _hipcc=/opt/rocm/bin/hipcc
  _rocm_root=$(dirname "$(dirname "$_hipcc")")
  _clangxx="$_rocm_root/lib/llvm/bin/clang++"
  [[ -x $_clangxx ]] || _clangxx="$_rocm_root/llvm/bin/clang++"
  [[ -x $_clangxx ]] || {
    printf 'smooth-randiance-rocm-git: no HIP-enabled clang++ under %s\n' "$_rocm_root" >&2
    return 1
  }

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DRAD_WITH_HIP=ON \
    -DRAD_GPU_TARGETS=gfx90a \
    -DRAD_WITH_FFMPEG=ON \
    -DRAD_BUILD_TESTS=OFF \
    -DRAD_HIP_VOPD_REPEATABLE=OFF \
    -DRAD_HIP_RPATH=OFF \
    -DCMAKE_HIP_COMPILER="$_clangxx" \
    -DCMAKE_HIP_COMPILER_ROCM_ROOT="$_rocm_root"
  # Let makepkg's own MAKEFLAGS drive parallelism (ninja consumes MAKEFLAGS).
  cmake --build build
}

package() {
  cd "$srcdir/$pkgname"
  DESTDIR="$pkgdir" cmake --install build

  # Guarantee the Apache-2.0 licence; NOTICE and third-party licences are
  # already shipped upstream under /usr/share/doc/radiance by CMake.
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # The ROCm clang driver bakes resource-dir RUNPATHs into everything it
  # links. amdhip64/hsa-runtime64 come from /opt/rocm/lib, already in
  # ld.so.conf via rocm-hip-runtime, so drop the insecure RUNPATHs; namcap
  # flags them and they are redundant at runtime.
  find "$pkgdir/usr" -type f \( -name '*.so' -o -perm -0100 \) -print0 |
    while IFS= read -r -d '' _f; do
      if [[ $(readelf -d "$_f" 2>/dev/null) == *'RUNPATH'* ]]; then
        patchelf --remove-rpath "$_f" 2>/dev/null || true
      fi
    done
}
