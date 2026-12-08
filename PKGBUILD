# shellcheck disable=SC2034,SC2128,SC2148,SC2154,SC2164
# Maintainer: Toria <ninetailedtori@uwu.gal>
# Maintainer: Darjan Krijan [https://disc-kuraudo.eu]
# Contributor: Jesse R Codling <codling@umich.edu>

url="https://www.amd.com/en/developer/aocl.html"
_major=6-0
pkgver=6.0.0
_sha256sum1=''
_sha256sum2=''

_fetch_data=$(curl -sA 'Mozilla' "${url}") && {
    _major=$(echo      "${_fetch_data}" | sed -n '/aocl-linux-aocc.*\.tar\.gz/s/.*aocl-\([0-9]\+-[0-9]\+\)-eula.*/\1/p'                 | head -1)
    pkgver=$(echo      "${_fetch_data}" | sed -n '/aocl-linux-aocc.*\.tar\.gz/s/.*aocl-linux-aocc-\([0-9]\+\.[0-9]\+\.[0-9]\+\).*/\1/p' | head -1)
    _sha256sum1=$(echo "${_fetch_data}" | sed -n '/aocl-linux-aocc.*\.tar\.gz/s/.*| \([a-f0-9]\{64\}\) |.*/\1/p'                        | head -1)
    _sha256sum2=$(echo "${_fetch_data}" | sed -n '/aocl-linux-gcc.*\.tar\.gz/s/.*| \([a-f0-9]\{64\}\) |.*/\1/p'                         | head -1)
}

pkgbase='aocl'
pkgname=('aocl-aocc' 'aocl-gcc')
pkgrel=2
pkgdesc="AMD Optimizing CPU Libraries"
arch=('x86_64')
license=('custom')
DLAGENTS=("https::/usr/bin/curl -A 'Mozilla' -fLC - --retry 3 --retry-delay 3 -o %o %u")
_url_aocc="https://download.amd.com/developer/eula/aocl/aocl-${_major}/aocl-linux-aocc-${pkgver:?}.tar.gz"
_url_gcc="https://download.amd.com/developer/eula/aocl/aocl-${_major}/aocl-linux-gcc-${pkgver:?}.tar.gz"
source=(
    "${_url_aocc}"
    "${_url_gcc}"
    "${pkgbase}-aocc.install"
    "${pkgbase}-gcc.install"
    "modulefile"
)
options=('staticlibs' '!strip')
makedepends=('curl' 'sed' 'patchelf')
optdepends=('environment-modules')
sha256sums=(
    "${_sha256sum1}"
    "${_sha256sum2}"
    'b6476908accbd0f7224a445191e03be9e0d9cf77961d1f12b46f5655b493375b'
    'f67509cb3cf055bda62cdde20715bc51ceb634f8b977c51f650a51529ad9ebc1'
    'bbf75a4d30aa4f8c4eb46d3c6193c011c43683352266fa56314f16212e409965'
)
# NB: I should've made my checksum variable lambdas such that they will find all
# sums, even if AMD change their website, but if they remove the `</td>` tag from
# the table (perhaps on some other browser environments this may happen) this may
# fail. In which case, we can possibly replace the lookahead. Alternatively, if
# all methods fail, use `updpkgsums`, or manual `sha256sum` and compare to
# upstream manually for safety.

# Helper functions
_install_aocl_variant() {
    local _variant="${1}"
    local aocl_prefix='/opt/aocl'
    local prefix="${pkgdir}${aocl_prefix}"
    mkdir -p "${prefix:?}"

    cd "${srcdir}/${pkgbase}-linux-${_variant}-${pkgver:?}"
    ./install.sh -t "${prefix:?}" -i lp64

    #-- strip unneeded directories
    # shellcheck disable=SC2086
    mv -t "${prefix:?}/" ${prefix:?}/${pkgver:?}/*
    rm -r "${prefix:?}/${pkgver:?}"
}

_patch_and_fix_aocl() {
    local _variant="${1}"
    local aocl_prefix='/opt/aocl'
    local prefix="${pkgdir}${aocl_prefix}"

    for _group in MT ST; do
        for _abi in LP64 ILP64; do
            #-- point libflame.so at its own ABI directory
            patchelf --set-rpath "${aocl_prefix}/${_variant}/${_group}/lib_${_abi}" \
                "${prefix:?}/${_variant}/${_group}/lib_${_abi}/libflame.so"
        done

        #-- fix amd-libs.cfg, pkgconfig, and cmake files containing ${pkgdir}
        find "${prefix:?}/${_variant}/${_group}" \( -name 'amd-libs.cfg' -o -name '*.pc' -o -name '*.cmake' -o -name '*_module' \) -exec sed -e "s:/.*/opt:/opt:g" -s -i {} \;

        #-- fix provided shell and module files to match ${aocl_prefix}
        sed -e "s:aocl/${pkgver:?}:aocl:g" -s -i ${prefix:?}/${_variant}/${_group}/*_module "${prefix:?}/${_variant}/${_group}/amd-libs.cfg"
    done
}

_setup_modulefile() {
    local _variant="${1}"
    local aocl_prefix='/opt/aocl'
    local prefix="${pkgdir}${aocl_prefix}"

    cp -t "${prefix:?}/${_variant}" "${srcdir}/modulefile"

    #-- sed to fix modulefile so it points correctly to the right version and
    #   root.
    # shellcheck disable=SC2016
    sed -i \
        -e "s|^set VERSION .*|set VERSION     \"${pkgver}\"|" \
        -e "s|^set MODULE_ROOT .*|set MODULE_ROOT \"\${BASE_DIR}/aocl/${_variant}/MT\"|" \
        -e 's|\(\${MODULE_ROOT}/lib\)$|\1_LP64|' \
        "${prefix:?}/${_variant}/modulefile"

    #-- Extra sed commands for gcc variant
    if [[ "${_variant}" == "gcc" ]]; then
        sed -e "s/aocc/gcc/g" \
            -e "s/conflict aocl-gcc/conflict aocl-aocc/g" \
            -i "${prefix:?}/${_variant}/modulefile"
    fi

    mkdir -p "${pkgdir}/usr/share/modules/modulefiles"
    ln -s "${aocl_prefix}/${_variant}/modulefile" "${pkgdir}/usr/share/modules/modulefiles/aocl-${_variant}"
}

package_aocl-aocc() {
    install="${pkgname}.install"
    _install_aocl_variant 'aocc'
    _patch_and_fix_aocl 'aocc'
    _setup_modulefile 'aocc'
}

package_aocl-gcc() {
    install="${pkgname}.install"
    _install_aocl_variant 'gcc'
    _patch_and_fix_aocl 'gcc'
    _setup_modulefile 'gcc'
}

# vim:set ts=4
