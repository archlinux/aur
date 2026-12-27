# Maintainer: Torleif Skår <torleif.skaar AT gmail DOT com>

_pkgname=xyce
pkgname="${_pkgname}-shylu"
pkgver=7.10.0
pkgrel=6
pkgdesc="Open-Source, SPICE-compatible, high-performance analog circuit simulator - ShyLU/OpenMP/Parallel support"
arch=("x86_64")
url="https://github.com/Xyce/xyce"
license=('GPL-3.0-or-later')
depends=(
    "openmpi"
    "fftw"
    "trilinos16"
    "glibc"
    "libstdc++"
    "libgcc"
    "libgomp"
    "libgfortran"
)
makedepends=(
    "git"
    "cmake"
    "make"
)
optdepends=(
    "adms: For compiling plugins using 'buildxyceplugin.sh'"
    "bash: For compiling plugins using 'buildxyceplugin.sh'"
    "python: For use with the Python-Xyce interface"
    "texlive-binextra: latexmk used to compile documentation"
)
provides=(
    'xyce'
)
conflicts=('xyce')
install=${_pkgname}.install
options=(!debug)

source=(
    "${pkgname}::git+${url}#tag=Release-${pkgver}"
    "0004-synchronize-buildxyceplugin-autotools.patch"
    "0005-differential-noise-analysis.patch"
)

b2sums=('6e51120fd8ba481bfd4a226f0a208eefc4511b4e666235a8715f1fa41d28329ce5ad467708d5081a93af2599b94eb4639dd0271dc8f8ecc34242f5bfaba57dc5'
        'fe67b289cc4c2055ca8c0ce4f666d6b206e4105afb156a3579742be65acec951af30dcdb6d921e84eb11de03368e284e9a207574ad1e6e28653c754395fcd048'
        'e922743799763cdf91f48ef3dd14a266ab1ec3701e1654cd681a97bd4517c6882065d52528c4189abb1a301652125969e9d0e2f5803564765818c7db03f0acf0')

prepare() {
    cd "${pkgname}"

    # Latex fails to build on newer than 2025.11 version
    # Patch the one macro that fails
    # see upstream issue: https://github.com/Xyce/Xyce/issues/177
    git cherry-pick -n 8135c4edf6c5b6209954974b319939b7bb107a3f

    # For multiple plugins (more than 2) we need to patch
    # see upstream issue: https://github.com/Xyce/Xyce/issues/148
    git cherry-pick -n 40f2ae39a9ca956a3d5757bef3d77aa5f2bcfdc5

    # Fix latex build issues
    # see upstream issue: https://github.com/Xyce/Xyce/issues/159
    git cherry-pick -n 6d70cd65deed524ccd3e4659079d123d664f2e67

    # Synchronize the CMake based buildxyceplugin script to be more like
    # the Autotools variant
    # see upstream MR: https://github.com/Xyce/Xyce/pull/173/
    patch -Np1 < "../0004-synchronize-buildxyceplugin-autotools.patch"

    # Fix parsing issues when using differential noise analysis
    # see upstream issue: https://github.com/Xyce/Xyce/issues/174
    patch -Np1 < "../0005-differential-noise-analysis.patch"

    # For Latex we need to disable the Sandia template:
    (
        cd doc
        local files=(
            "Reference_Guide/Xyce_RG.tex"
            "Users_Guide/Xyce_UG.tex"
        )

        for f in "${files[@]}"; do
            sed -i \
                -e '/^%*\\documentclass.*SANDreport/s/^%*/%/' \
                -e '/^%*\\usepackage.*\[sand\]/s/^%*/%/' \
                -e '/^%*\\documentclass.*scrreprt/s/^%*//' \
                -e '/^%*\\usepackage.*\[report\]/s/^%*//' \
                "$f"
        done
    )
}

build() {
    local xyce_options=(
        -D Trilinos_DIR="/usr/lib/trilinos16/cmake/Trilinos"
        -D Xyce_PLUGIN_SUPPORT=ON
        -D Xyce_AMESOS2_SHYLUBASKER=ON
        -D Xyce_PARALLEL_MPI=ON
    )

    local cmake_options=(
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_POSITION_INDEPENDENT_CODE=ON
        -D CMAKE_INSTALL_PREFIX="/usr"
    )
    cmake \
        "${xyce_options[@]}"    \
        "${cmake_options[@]}"   \
        -B build                \
        -S "${pkgname}"

    cmake --build build

    # Build documentation (only if latexmk is available)
    if command -v latexmk &> /dev/null; then
        (
            cd "${srcdir}/${pkgname}/doc/Users_Guide/"
            make
        )

        (
            cd "${srcdir}/${pkgname}/doc/Reference_Guide/"
            make
        )
    else
        printf "\tlatexmk not installed => Skipping documentation\n"
    fi
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
    # Remove 'admsXml' - Already have it from adms
    if [[ -e ${pkgdir}/usr/bin/admsXml ]]; then
        rm "${pkgdir}/usr/bin/admsXml"
    fi
    # Remove the /doc/ files
    rm -r "${pkgdir}/usr/doc"
    # Install the docs:
    (
        cd "${srcdir}/${pkgname}/doc"

        REFGUIDE="Reference_Guide/Xyce_RG.pdf"
        USERGUIDE="Users_Guide/Xyce_UG.pdf"
        # Reference Guide
        if [[ -e "${REFGUIDE}" ]]; then
            install -Dm0644 "${REFGUIDE}" "${pkgdir}/usr/share/doc/${pkgname}/Xyce_RG.pdf"
        fi

        # User guide
        if [[ -e "${USERGUIDE}" ]]; then
            install -Dm0644 "${USERGUIDE}" "${pkgdir}/usr/share/doc/${pkgname}/Xyce_UG.pdf"
        fi
    )
}

# vim: set ts=4 sw=4 et:
