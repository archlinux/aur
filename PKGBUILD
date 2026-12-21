# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>

pkgname=intel-opencl-icd-legacy1-bin
pkgver=24.35.30872.36
pkgrel=1
_igcver=1.0.17537.24
_gmmver=22.5.0
_clangrev=470cf0018e1ef6fc92eda1356f5f31f7da452abc
pkgdesc='Intel OpenCL driver for Gen8, Gen9 and Gen11 GPUs (legacy1 binaries)'
arch=('x86_64')
url='https://github.com/intel/compute-runtime'
license=('MIT' 'NCSA' 'BSD-3-Clause' 'Apache-2.0' 'Apache-2.0 WITH LLVM-exception')
depends=('glibc' 'libgcc' 'libstdc++' 'zlib')
makedepends=('patchelf')
checkdepends=('python')
optdepends=('ocl-icd: OpenCL ICD loader'
            'libdrm: VA-API media sharing'
            'libva: VA-API media sharing')
provides=('opencl-driver')
conflicts=('intel-compute-runtime-legacy' 'intel-compute-runtime-legacy-bin')
options=('!strip' '!debug')

_runtime="$url/releases/download/$pkgver"
_igc="https://github.com/intel/intel-graphics-compiler/releases/download/igc-$_igcver"
source=("$_runtime/intel-opencl-icd-legacy1_${pkgver}_amd64.deb"
        "$_runtime/libigdgmm12_${_gmmver}_amd64.deb"
        "$_igc/intel-igc-core_${_igcver}_amd64.deb"
        "$_igc/intel-igc-opencl_${_igcver}_amd64.deb")
noextract=("${source[@]##*/}")
source+=("igc-$_igcver-LICENSE.md::https://raw.githubusercontent.com/intel/intel-graphics-compiler/igc-$_igcver/LICENSE.md"
         "opencl-clang-${_clangrev:0:7}-LICENSE::https://raw.githubusercontent.com/intel/opencl-clang/$_clangrev/LICENSE"
         'ffi_test.py')
sha256sums=('bbe71e4f414259e06a10cde72c29a2bd78d41b2bb2f6f8463b1806797fe66e85'
            'cc29d14df83cff1b3c6a66baa39257f0211b168ab43a99c2dc62a3734431bc23'
            'c1e1ecdfe2064c047c552651cfdcdafc504f2033afafba65654338b880048b67'
            'dd016400f87fa2b6a9fa9fbcca7eb4a2629174a29de679709f9bec5cede88b0e'
            '8b2cd951f44d1fbe6adcf112e1f3a0cc989c89c8889a1c48dea5f7ece10ba9c9'
            'd476f6b9b9cf324481b1b8bd1a5d84dc42c9ae0870b0e2458eceaa2a57b8d7bf')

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
    install -Dm755 -t driver "$lib/intel-opencl/libigdrcl_legacy1.so" \
        usr/local/lib/{libigc.so.1,libigdfcl.so.1,libopencl-clang.so.14}
    install -m755 "$lib/libigdgmm.so.12" driver/libigdgmm_legacy1.so.12

    cd driver
    # The current media driver can already have libigdgmm.so.12 loaded. Isolate
    # both the SONAME and the global symbols of the older GMM.
    nm -D --defined-only -P libigdgmm_legacy1.so.12 |
        awk '{ print $1, "legacy1_" $1 }' > gmm.symbols
    patchelf --set-soname libigdgmm_legacy1.so.12 \
        --rename-dynamic-symbols gmm.symbols libigdgmm_legacy1.so.12
    patchelf --replace-needed libigdgmm.so.12 libigdgmm_legacy1.so.12 \
        --rename-dynamic-symbols gmm.symbols --set-rpath '$ORIGIN' libigdrcl_legacy1.so

    # The ICD loads IGC on demand. Its frontend must find the matching Clang.
    patchelf --set-rpath '$ORIGIN' libigdfcl.so.1
    patchelf --remove-rpath libopencl-clang.so.14
}

check() {
    python -I ffi_test.py
}

package() {
    local libdir=/usr/lib/intel-opencl-legacy1
    local licenses="$pkgdir/usr/share/licenses/$pkgname"
    install -Dm755 -t "$pkgdir$libdir" driver/{libigdrcl_legacy1.so,libigdgmm_legacy1.so.12} \
        driver/{libigc.so.1,libigdfcl.so.1,libopencl-clang.so.14}
    install -d "$pkgdir/etc/OpenCL/vendors"
    printf '%s\n' "$libdir/libigdrcl_legacy1.so" > "$pkgdir/etc/OpenCL/vendors/intel_legacy1.icd"

    install -Dm644 usr/share/doc/intel-opencl-icd-legacy1/copyright "$licenses/LICENSE.compute-runtime"
    install -m644 usr/share/doc/libigdgmm12/copyright "$licenses/LICENSE.gmmlib"
    install -m644 "igc-$_igcver-LICENSE.md" "$licenses/LICENSE.igc"
    install -m644 "opencl-clang-${_clangrev:0:7}-LICENSE" "$licenses/LICENSE.opencl-clang"
    install -m644 -t "$licenses" usr/local/lib/igc/NOTICES.txt
}
