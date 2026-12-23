# Maintainer: Torleif Skår <torleif.skaar AT gmail DOT com>
pkgname=vacask
pkgver=0.4
pkgrel=1
pkgdesc="Verilog-A Circuit Analysis Kernel is an analog circuit simulator"
arch=(
    'x86_64'
    'aarch64'
)
url="https://codeberg.org/arpadbuermen/VACASK"
license=('AGPL-3.0-or-later')
depends=(
    'openvaf-r'
    'suitesparse'
    'boost-libs'
    'glibc'
    'libstdc++'
    'libgcc'
    'libgomp'
    'openblas'
    'python'
    'fftw'
)
makedepends=(
    'git'
    'gcc'
    'cmake'
    'ninja'
    'boost'
    'bison'
    'flex'
    'tomlplusplus'
    # For CADNIP_PARSERS
    'rust'
    'corrosion'
)
checkdepends=(
    'python-numpy'
    'python-scipy'
    'python-matplotlib'
)
optdepends=(
    'python-scikit-rf: For converting from touchstone to VACASK'
    'superlu_mt: Alternative backend'
)
options=(!lto)
source=(
    "${pkgname}::git+${url}#tag=_${pkgver}"
    "NetlistParsers::git+https://github.com/NyanCAD/NetlistParse.rs.git#commit=d565fd3e359893fbc4376bb9c7b5608ef786e6bb"
)
b2sums=('de2f21ed0127877bce7fccff297bbf9240be367ca92fe94bbabacd141809fb69843d9df1a87bdee0e7e9715cd38cff3566e513f8de9c9891cb97bb678a5e2c18'
        '1cbe8b3259e8d10d66bd14b314b7f7fdc8b927f9f6961b3ed77b148016e13f1b31f271bf45726858dd18da8f269106d0fa62d8c8c9c5bdf96db869fae0f84a24')

build() {
    # In case one uses march=native and have AVX2 support,
    # it segfaults when trying to align with 256 bits
    export CXXFLAGS="${CXXFLAGS} -mprefer-vector-width=128"

    local cmake_options=(
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
        -D BLA_VENDOR="OpenBLAS"
    )

    local vacask_options=(
        # Cadnip parsers support: for alternative backends (Spice/Spectre)
        -D CADNIP_PARSERS="ON"
        -D CORROSION_USE_SYSTEM="ON"
        -D NETLIST_RS_DIR="${srcdir}/NetlistParsers"
        # SuperLU_mt backend support
        -D SuperluMT_DIR="/usr"
        -D SIM_SUPERLU_INCLUDE="/usr/include/superlu_mt/"
    )

    cmake \
        "${cmake_options[@]}" \
        "${vacask_options[@]}" \
        -B build \
        -S "${pkgname}"

    cmake --build build
}

check() {
    local excluded_tests=(
        # Buggy test
        "test_pnoise1.sim"
    )
    local ctest_flags=(
        --test-dir build
        # show the stdout and stderr when the test fails
        --output-on-failure
        # execute tests in parallel
        --parallel $(nproc)
        # exclude tests
        --exclude-regex "$(IFS='|'; echo "${excluded_tests[*]}")"
        # Exclude IHP PDK tests
        --label-exclude "requires_ihp_pdk"
    )
    echo "${ctest_flags[@]}"
    ctest "${ctest_flags[@]}"
}

package() {
    DESTDIR="${pkgdir}" cmake --install build

    # Remove redudant openvaf-r
    rm "${pkgdir}/usr/bin/openvaf-r"
}

# vim: ts=4 sw=4 et:
