# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=intel-compute-runtime-git
pkgver=22.43.24558.r14955.g96995838ef
pkgrel=1
_igsc_sover=1
_libnl_sover=200
pkgdesc='Intel(R) Graphics Compute Runtime for oneAPI Level Zero and OpenCL(TM) Driver (git version)'
arch=('x86_64')
url='https://01.org/compute-runtime/'
license=('MIT')
depends=(
    'glibc'
    'intel-gmmlib'
    'intel-graphics-compiler-git'
    'libgcc'
    'libstdc++')
makedepends=(
    'cmake'
    'git'
    'igsc<2.0.0'
    'level-zero-headers-git'
    'libnl>=3.0.0'
    'libnl<4.0.0'
    'libva'
    'systemd-libs')
optdepends=(
    'igsc<2.0.0: for discrete GPU firmware enumeration through Level Zero' # libigsc.so.1
    'libdrm: for cl_intel_va_api_media_sharing OpenCL extension'
    'libnl>=3.0.0: for using Fabric related APIs in Level Zero' # libnl-genl-3.so.200
    'libnl<4.0.0: for using Fabric related APIs in Level Zero' # libnl-genl-3.so.200
    'libva: for cl_intel_va_api_media_sharing OpenCL extension'
    'systemd-libs: for using Sysman events API in Level Zero' # libudev.so
)
provides=('intel-compute-runtime' 'opencl-driver' 'level-zero-driver')
conflicts=('intel-compute-runtime')
source=('git+https://github.com/intel/compute-runtime.git'
        '010-intel-compute-runtime-disable-werror.patch')
sha256sums=('SKIP'
            '9dbe87ce1710216becad87e7b71a5215b9fe939c2d6dca73ddbf5201cf979aae')

prepare() {
    patch -d compute-runtime -Np1 -i "${srcdir}/010-intel-compute-runtime-disable-werror.patch"
}

pkgver() {
    git -C compute-runtime describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
    # ${${pkgver#*.}%.*} not supported by bash?
    # Fix runtime error in blender
    export CXXFLAGS+=' -DSANITIZER_BUILD=1'
    export CFLAGS+=' -DSANITIZER_BUILD=1'
    
    # fix warning: "_FORTIFY_SOURCE" redefined
    # note: upstream forces _FORTIFY_SOURCE=2
    export CFLAGS="${CFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    export CXXFLAGS="${CXXFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    
    # opencl-headers supported by upstream is already in the source tree
    # https://github.com/intel/compute-runtime/blob/26.44.40734.8/third_party/opencl_headers/.version#L2
    local _opencl_headers_dir="${srcdir}/compute-runtime/third_party/opencl_headers"
    export CXXFLAGS+=" -isystem${_opencl_headers_dir}"
    
    cmake -B build -S compute-runtime \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='Release' \
        -DCMAKE_INSTALL_LIBDIR:PATH='lib' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DNEO_BUILD_UNVERSIONED_OCLOC:BOOL='ON' \
        -DNEO_DISABLE_LD_GOLD:BOOL='ON' \
        -DNEO_OCL_VERSION_MAJOR:STRING="${pkgver%%.*}" \
        -DNEO_OCL_VERSION_MINOR:STRING="$(cut -d '.' -f2 <<< "$pkgver")" \
        -DNEO_VERSION_BUILD:STRING="$(cut -d '.' -f3 <<< "$pkgver")" \
        -DKHRONOS_GL_HEADERS_DIR:PATH='/usr/include' \
        -DKHRONOS_HEADERS_DIR:PATH="$_opencl_headers_dir" \
        -DSKIP_UNIT_TESTS:BOOL='ON' \
        -Wno-author
    cmake --build build
}

check() {
    if ! strings build/bin/libze_intel_gpu.so | grep -q "libigsc\.so\.${_igsc_sover}"
    then
        printf '%s\n' "libigsc soname mismatch in libze_intel_gpu.so" >&2
        exit 1
    fi
    
    if ! strings build/bin/libze_intel_gpu.so | grep -q "libnl-genl-3\.so\.${_libnl_sover}"
    then
        printf '%s\n' "libnl-genl-3 soname mismatch in libze_intel_gpu.so" >&2
        exit 1
    fi
    
    if ! strings build/bin/libze_intel_gpu.so | grep -q 'libudev\.so'
    then
        printf '%s\n' 'libudev.so missing in libze_intel_gpu.so' >&2
        exit 1
    fi
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -D -m644 compute-runtime/LICENSE.md -t "${pkgdir}/usr/share/licenses/${pkgname}"
    ln -s "$(find "${pkgdir}/usr/lib" -regex '.*libze_intel_gpu.so.[0-9]+' -exec basename {} +)" "${pkgdir}/usr/lib/libze_intel_gpu.so"
}
