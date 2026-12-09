# Maintainer: lucas007 <lucaszhou007@163.com>

# radiance CDNA2 fork (tocque/radiance-cdna2), built exclusively for gfx90a
# (AMD Instinct MI200: MI210/MI250). RAD_GPU_TARGETS is pinned to gfx90a and
# RAD_WITH_HIP=ON, so this package never ships a host-only or wrong-arch build.
# The repo has no release tags; pkgver is the commit count plus short hash of
# the pinned commit. lilac advances _commit on each upstream push; that diff
# line is what lets the -git package pass the AUR gate.
pkgname=radiance-cdna2-git
_commit=ffc6c53ecaac7520807b5ca2483a076bd08732e1
pkgver=2.7.0.r1340.gffc6c53
pkgrel=1
pkgdesc='C++20/HIP inference server for AMD CDNA2 (gfx90a, MI200), OpenAI-compatible HTTP API'
arch=('x86_64')
url='https://github.com/tocque/radiance-cdna2'
license=('Apache-2.0')
depends=(
  'gcc-libs'
  'glibc'
  'ffmpeg'
  'rocm-hip-runtime'
  'openblas'
)
makedepends=(
  'cmake'
  'ninja'
  'git'
  'patchelf'
  'rocm-hip-sdk'
)
optdepends=(
  'curl: hfget.sh model-download helper'
  'jq: hfget.sh'
  'python: rad-export tool'
  'python-huggingface-hub: rad-export HF checkpoint downloads'
  'python-safetensors: rad-export checkpoint conversion'
  'python-pytorch-rocm-gfx90a: rad-export finetuning on MI200'
)
# Upstream radiance-inference on AUR installs the same binaries and data under
# the same prefix; only one may be installed.
conflicts=('radiance-inference' 'radiance-inference-git')
options=('!lto' '!debug')
source=(
  "$pkgname::git+https://github.com/tocque/radiance-cdna2.git#commit=$_commit"
  'inkling2-format-security.patch'
  'qwenimageeditplus-format-security.patch'
)
sha512sums=('SKIP'
            'dbd208b84a6b8c6dca48ea621b7001be1c26c28f5a19c6cb3c7d2407348300eebeaab756cc757be708ff97b364b0964b1bb65cf38f7f20866d53eb9c1d699cdd'
            'ab886cacfa2413fa8ca9ee37dc0b7d43693025f37728e6039b96e72761795810c99a016834acd5366f34e1e0be3a8583637707eb6c0f2688f10141944b4014e5')

pkgver() {
  cd "$srcdir/$pkgname"
  # No tags upstream: count commits and append the short hash of the pin.
  printf '2.7.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/$pkgname"
  # Arch's CXXFLAGS carry -Werror=format-security; upstream's nm.f(format, ...)
  # helper is called with a runtime string in these two arch plugins. Same
  # fixes as the existing radiance-inference AUR package; patch paths are
  # a/radiance/... so -p2 resolves inside this checkout.
  patch -N -p2 -i "$srcdir/inkling2-format-security.patch"
  patch -N -p2 -i "$srcdir/qwenimageeditplus-format-security.patch"
}

build() {
  cd "$srcdir/$pkgname"
  # CMake >= 4 does not support the hipcc wrapper as CMAKE_HIP_COMPILER and
  # cannot find the ROCm root unless hipconfig is on PATH. Derive both from
  # the hipcc that the toolchain package installs (the AUR rocm-gfx90a-bin
  # stack puts it in /opt/rocm/bin, with HIP-enabled clang in lib/llvm/bin).
  local _hipcc _rocm_root _clangxx
  _hipcc=$(command -v hipcc) || _hipcc=/opt/rocm/bin/hipcc
  _rocm_root=$(dirname "$(dirname "$_hipcc")")
  _clangxx="$_rocm_root/lib/llvm/bin/clang++"
  [[ -x $_clangxx ]] || _clangxx="$_rocm_root/llvm/bin/clang++"
  [[ -x $_clangxx ]] || {
    printf 'radiance-cdna2-git: no HIP-enabled clang++ under %s\n' "$_rocm_root" >&2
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
    -DCMAKE_HIP_COMPILER="$_clangxx" \
    -DCMAKE_HIP_COMPILER_ROCM_ROOT="$_rocm_root"
  # Let makepkg's own MAKEFLAGS drive parallelism (ninja consumes MAKEFLAGS).
  cmake --build build
}

package() {
  cd "$srcdir/$pkgname"
  DESTDIR="$pkgdir" cmake --install build

  # Upstream's install rules miss data/recipes/*.recipe (the Docker image adds
  # them separately); rad-convert needs them for quantisation recipes.
  install -d "$pkgdir/usr/share/radiance/recipes"
  install -m644 data/recipes/*.recipe -t "$pkgdir/usr/share/radiance/recipes/"

  # Apache-2.0 plus NOTICE as required by the licence; third-party licences
  # are already installed under /usr/share/doc/radiance by CMake.
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"

  # The ROCm clang driver bakes resource-dir RUNPATHs into everything it
  # links. amdhip64/hsa-runtime64 come from /opt/rocm/lib, which is already
  # in ld.so.conf via rocm-hip-runtime, so drop the insecure RUNPATHs;
  # namcap flags them and they are redundant at runtime.
  find "$pkgdir/usr" -type f \( -name '*.so' -o -perm -0100 \) -print0 |
    while IFS= read -r -d '' _f; do
      if [[ $(readelf -d "$_f" 2>/dev/null) == *'RUNPATH'* ]]; then
        patchelf --remove-rpath "$_f" 2>/dev/null || true
      fi
    done
}
