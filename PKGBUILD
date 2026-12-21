# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>
#
# Enable Intel compute runtime on legacy devices with modern graphics stack.

pkgbase=intel-compute-runtime-legacy1-bin
pkgname=(
    'intel-compute-runtime-legacy1-common-bin'
    'intel-opencl-icd-legacy1-bin'
    'intel-level-zero-gpu-legacy1-bin'
)
pkgver=24.35.30872.36
pkgrel=2
_lzver=1.5.30872.36
_igcver=1.0.17537.24
_gmmver=22.5.0
_clangrev=470cf0018e1ef6fc92eda1356f5f31f7da452abc
pkgdesc='Intel OpenCL and Level Zero drivers for legacy GPUs (legacy1 binaries)'
arch=('x86_64')
url='https://github.com/intel/compute-runtime'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('patchelf')
checkdepends=('python' 'zlib')
options=('!strip' '!debug')

_private=intel-compute-runtime-legacy1
_runtime="$url/releases/download/$pkgver"
_igc="https://github.com/intel/intel-graphics-compiler/releases/download/igc-$_igcver"
source=("$_runtime/intel-opencl-icd-legacy1_${pkgver}_amd64.deb"
        "$_runtime/intel-level-zero-gpu-legacy1_${_lzver}_amd64.deb"
        "$_runtime/libigdgmm12_${_gmmver}_amd64.deb"
        "$_igc/intel-igc-core_${_igcver}_amd64.deb"
        "$_igc/intel-igc-opencl_${_igcver}_amd64.deb")
noextract=("${source[@]##*/}")
source+=("igc-$_igcver-LICENSE.md::https://raw.githubusercontent.com/intel/intel-graphics-compiler/igc-$_igcver/LICENSE.md"
         "opencl-clang-${_clangrev:0:7}-LICENSE::https://raw.githubusercontent.com/intel/opencl-clang/$_clangrev/LICENSE"
         'ffi_test.py')
sha256sums=('bbe71e4f414259e06a10cde72c29a2bd78d41b2bb2f6f8463b1806797fe66e85'
            '40dfbd15ab62de036a00824b304a2aa1fa2d81ad60ef83da09cfe3c5a80c429f'
            'cc29d14df83cff1b3c6a66baa39257f0211b168ab43a99c2dc62a3734431bc23'
            'c1e1ecdfe2064c047c552651cfdcdafc504f2033afafba65654338b880048b67'
            'dd016400f87fa2b6a9fa9fbcca7eb4a2629174a29de679709f9bec5cede88b0e'
            '8b2cd951f44d1fbe6adcf112e1f3a0cc989c89c8889a1c48dea5f7ece10ba9c9'
            'd476f6b9b9cf324481b1b8bd1a5d84dc42c9ae0870b0e2458eceaa2a57b8d7bf'
            '2b9885cb982caa38cfc41e68526e9f67cfd931e1bd99ccbcdec10de1b72e4384')

prepare() {
    local deb
    for deb in "${noextract[@]}"; do
        # The unversioned OpenCL Clang library is a second copy of the same file.
        bsdtar -xOf "$deb" 'data.tar.*' |
            bsdtar -xf - --exclude './usr/local/lib/libopencl-clang.so'
    done
}

build() {
    local lib="usr/lib/$CARCH-linux-gnu"
    local gmm=libigdgmm_legacy1.so.12
    local ze=libze_intel_gpu_legacy1.so.1

    # Mirror the installed layout so check() exercises both relative search
    # paths.
    install -Dm755 -t "driver/$_private" "$lib/intel-opencl/libigdrcl_legacy1.so" \
        usr/local/lib/{libigc.so.1,libigdfcl.so.1,libopencl-clang.so.14}
    install -m755 "$lib/libigdgmm.so.12" "driver/$_private/$gmm"
    install -m755 "$lib/$ze" "driver/$ze"

    # The current media driver can already have libigdgmm.so.12 loaded. Isolate
    # both the SONAME and the global symbols of the older GMM.
    cd "driver/$_private"
    nm -D --defined-only -P "$gmm" | awk '{ print $1, "legacy1_" $1 }' > gmm.symbols
    patchelf --set-soname "$gmm" --rename-dynamic-symbols gmm.symbols "$gmm"
    patchelf --replace-needed libigdgmm.so.12 "$gmm" --rename-dynamic-symbols gmm.symbols \
        --set-rpath '$ORIGIN' libigdrcl_legacy1.so
    patchelf --replace-needed libigdgmm.so.12 "$gmm" --rename-dynamic-symbols gmm.symbols \
        --set-rpath "\$ORIGIN/$_private" "../$ze"

    # The drivers load IGC on demand. Its frontend must find the matching
    # Clang.
    patchelf --set-rpath '$ORIGIN' libigdfcl.so.1
    patchelf --remove-rpath libopencl-clang.so.14
}

check() {
    python -I ffi_test.py
}

package_intel-opencl-icd-legacy1-bin() {
    pkgdesc='Intel OpenCL driver for Gen8, Gen9 and Gen11 GPUs (legacy1 binaries)'
    depends+=("intel-compute-runtime-legacy1-common-bin=$pkgver-$pkgrel")
    optdepends=('ocl-icd: OpenCL ICD loader'
                'libdrm: VA-API media sharing'
                'libva: VA-API media sharing')
    provides=('opencl-driver')
    conflicts=('intel-compute-runtime-legacy' 'intel-compute-runtime-legacy-bin')

    install -Dm755 -t "$pkgdir/usr/lib/$_private" "driver/$_private/libigdrcl_legacy1.so"
    install -d "$pkgdir/etc/OpenCL/vendors"
    printf '/usr/lib/%s/libigdrcl_legacy1.so\n' "$_private" > "$pkgdir/etc/OpenCL/vendors/intel_legacy1.icd"
    install -Dm644 usr/share/doc/intel-opencl-icd-legacy1/copyright \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE.compute-runtime"
}

package_intel-level-zero-gpu-legacy1-bin() {
    pkgdesc='Intel Level Zero driver for supported Gen9 and Gen11 GPUs (legacy1 binaries)'
    depends+=("intel-compute-runtime-legacy1-common-bin=$pkgver-$pkgrel")
    optdepends=('level-zero-loader: oneAPI Level Zero loader')
    provides=('level-zero-driver')
    conflicts=('intel-compute-runtime-legacy' 'intel-compute-runtime-legacy-bin')

    # The loader discovers the legacy SONAME alongside the current Intel driver.
    install -Dm755 -t "$pkgdir/usr/lib" driver/libze_intel_gpu_legacy1.so.1
    install -Dm644 usr/share/doc/intel-level-zero-gpu-legacy1/copyright \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE.compute-runtime"
}

package_intel-compute-runtime-legacy1-common-bin() {
    pkgdesc='Private GMM and compiler libraries for the Intel legacy1 compute drivers'
    license=('MIT' 'NCSA' 'BSD-3-Clause' 'Apache-2.0' 'Apache-2.0 WITH LLVM-exception')
    depends+=('zlib')

    install -Dm755 -t "$pkgdir/usr/lib/$_private" \
        "driver/$_private"/{libigdgmm_legacy1.so.12,libigc.so.1,libigdfcl.so.1,libopencl-clang.so.14}

    local licenses="$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 usr/share/doc/libigdgmm12/copyright "$licenses/LICENSE.gmmlib"
    install -m644 "igc-$_igcver-LICENSE.md" "$licenses/LICENSE.igc"
    install -m644 "opencl-clang-${_clangrev:0:7}-LICENSE" "$licenses/LICENSE.opencl-clang"
    install -m644 -t "$licenses" usr/local/lib/igc/NOTICES.txt
}
