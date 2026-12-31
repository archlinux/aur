# Maintainer: Kazoku <k4zoku@pm.me>

_pkgbase=dearsql
_tag=1077995b7e54e2f4f42c2002d73a4a95ade78c99
_vcpkg_commit=77df67cfff9c12ccfdb52284e07c87c75092f723
_mongo_patch_commit=bd93b56711a393a3c498991e023f94b7542832bb
pkgname=${_pkgbase}
pkgver=0.8.10
pkgrel=1
pkgdesc="Cross-platform SQL database client"
arch=('x86_64')
url="https://github.com/dunkbing/dearsql"
license=('LicenseRef-FSL')
depends=('freetds' 'gtk4' 'libepoxy' 'libsecret' 'libx11')
makedepends=(
    'autoconf'
    'autoconf-archive'
    'automake'
    'cmake'
    'curl'
    'git'
    'gnutls'
    'krb5'
    'libltdl'
    'libtirpc'
    'ninja'
    'pkgconf'
    'python'
    'unzip'
    'gperf'
    'zip'
)
options=('!lto' '!debug')
source=(
    "${_pkgbase}::git+${url}.git#commit=${_tag}"
    "vcpkg-${_vcpkg_commit}.tar.gz::https://github.com/microsoft/vcpkg/archive/${_vcpkg_commit}.tar.gz"
    "mongo-cmake-4.4.patch::https://raw.githubusercontent.com/microsoft/vcpkg/${_mongo_patch_commit}/ports/mongo-c-driver/cmake-4.4.patch"
)
sha256sums=('fb3ee4b4a12a7347eb7397e1eab9da576fc1d85ab47ceb6995f27db182221ee3'
            '0edebdc4f04b88ec608b1a35bff67132d4686e4059bb06a528c2664a5436937e'
            '138092b6f9a01ea46325fa55813350578719cf901c56e69166d7466ef2d03d84')

prepare() {
    git -C "${_pkgbase}" submodule update --init --recursive
    if [[ -d "vcpkg-${_vcpkg_commit}" ]]; then
        rm -rf vcpkg
        mv "vcpkg-${_vcpkg_commit}" vcpkg
    fi
    sed -i '/"builtin-baseline":/d' "${_pkgbase}/vcpkg.json"
    sed -i 's/"dependencies": \[/"dependencies": ["miniz",/' "${_pkgbase}/vcpkg.json"
    rm -rf vcpkg-overlay
    mkdir -p vcpkg-overlay/mongo-c-driver
    cp -a vcpkg/ports/mongo-c-driver/. vcpkg-overlay/mongo-c-driver/
    cp "$srcdir/mongo-cmake-4.4.patch" \
        vcpkg/ports/mongo-c-driver/
    cp "$srcdir/mongo-cmake-4.4.patch" \
        vcpkg-overlay/mongo-c-driver/
    sed -i \
        '/remove_abs_patch.cmake/a\        mongo-cmake-4.4.patch' \
        vcpkg-overlay/mongo-c-driver/portfile.cmake
    cp -a vcpkg-overlay/mongo-c-driver "${_pkgbase}/cmake/ports-linux/"
    sed -i \
        '/-DOPENSSL_USE_STATIC_LIBS=ON/a\            -DZLIB_LIBRARY_RELEASE=/usr/lib/libz.so\
            -DZLIB_LIBRARY_DEBUG=/usr/lib/libz.so\
            -DHAVE_BIO_GET_DATA=1' \
        "${_pkgbase}/external/libdearsql/cmake/FreeTDS.cmake"

    ./vcpkg/bootstrap-vcpkg.sh -disableMetrics
}

build() {
    export VCPKG_ROOT="$srcdir/vcpkg"
    export VCPKG_BUILD_TYPE=release
    export VCPKG_DISABLE_METRICS=1
    export VCPKG_DOWNLOADS="$srcdir/vcpkg-downloads"
    export CFLAGS="${CFLAGS} -Wno-error=override-init"

    cmake -S "${srcdir}/${_pkgbase}" -B "${srcdir}/build" \
        -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DVCPKG_BUILD_TYPE=release \
        -DVCPKG_TARGET_TRIPLET=x64-linux \
        -DVCPKG_OVERLAY_PORTS="${srcdir}/vcpkg-overlay" \
        -DVCPKG_OVERLAY_TRIPLETS="${srcdir}/${_pkgbase}/cmake/triplets"
    cmake --build "${srcdir}/build" --target "${_pkgbase}"
}

package() {
    DESTDIR="${pkgdir}" cmake --install "${srcdir}/build" --prefix /usr
    install -Dm644 "${srcdir}/${_pkgbase}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
