# Maintainer: taotieren <admin@taotieren.com>

pkgname=qsoc-git
pkgver=2.15.4.r0.g26c9e04
pkgrel=1
epoch=
pkgdesc="QSoC - Quick System on Chip Studio"
arch=($CARCH)
url="https://github.com/vowstar/qsoc"
license=('Apache-2.0')
_qt=qt6
groups=()
depends=(
    glibc
    libgcc
    libstdc++
    hicolor-icon-theme
    $_qt-base
    $_qt-declarative
    $_qt-svg
    $_qt-5compat
    zlib
)
makedepends=(
    cmake
    cppcheck
    boost
    ninja
    git
    $_qt-5compat
    $_qt-tools
    pkgconf
    sqlite
    vulkan-headers
)
optdepends=()
checkdepends=()
optdepends=()
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
replaces=()
backup=()
options=('!makeflags' '!debug')
install=
changelog=
source=(
    "${pkgname}::git+${url}.git"
    "slang::git+https://github.com/MikePopoloski/slang.git"
    "json::git+https://github.com/nlohmann/json.git"
    "yaml::git+https://github.com/jbeder/yaml-cpp.git"
    "qschematic::git+https://github.com/simulton/QSchematic.git"
    "gpds::git+https://github.com/simulton/gpds.git"
    "csv::git+https://github.com/d99kris/rapidcsv.git"
    "inja::git+https://github.com/pantor/inja.git"
    "antlr4::git+https://github.com/antlr/antlr4.git"
    "systemrdl::git+https://github.com/vowstar/systemrdl-toolkit.git"
    "fmt::git+https://github.com/fmtlib/fmt.git"
    "replxx::git+https://github.com/AmokHuginnsson/replxx.git"
    "libssh2::git+https://github.com/libssh2/libssh2.git"
    "cmark-gfm::git+https://github.com/github/cmark-gfm.git"
    "lexbor::git+https://github.com/lexbor/lexbor.git"
    "uvm-core::git+https://github.com/accellera-official/uvm-core.git"
    "z3::git+https://github.com/Z3Prover/z3.git"
    "aws-lc::git+https://github.com/aws/aws-lc.git"
    "boost-regex::git+https://github.com/MikePopoloski/regex.git"
    "tomlplusplus::git+https://github.com/marzer/tomlplusplus.git"
)
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')
validpgpkeys=()
noextract=()

pkgver() {
    cd "${srcdir}/${pkgname}"
    ( 
        set -o pipefail
        git describe --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/./g' ||
        printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    )
}

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx

    cd "${srcdir}/${pkgname}/"
    git submodule init
    git config submodule.external/slang.url "$srcdir/slang"
    git config submodule.external/json.url "$srcdir/json"
    git config submodule.external/yaml.url "$srcdir/yaml"
    git config submodule.external/qschematic.url "$srcdir/qschematic"
    git config submodule.external/gpds.url "$srcdir/gpds"
    git config submodule.external/csv.url "$srcdir/csv"
    git config submodule.external/inja.url "$srcdir/inja"
    git config submodule.external/antlr4.url "$srcdir/antlr4"
    git config submodule.external/mbedtls.url "$srcdir/systemrdl"
    git config submodule.external/fmt.url "$srcdir/fmt"
    git config submodule.external/replxx.url "$srcdir/replxx"
    git config submodule.external/libssh2.url "$srcdir/libssh2"
    git config submodule.external/cmark-gfm.url "$srcdir/cmark-gfm"
    git config submodule.external/lexbor.url "$srcdir/lexbor"
    git config submodule.external/uvm-core.url "$srcdir/uvm-core"
    git config submodule.external/z3.url "$srcdir/z3"
    git config submodule.external/aws-lc.url "$srcdir/aws-lc"
    git config submodule.external/boost-regex.url "$srcdir/boost-regex"
    git config submodule.external/tomlplusplus.url "$srcdir/tomlplusplus"
    git -c protocol.file.allow=always submodule update
}

build() {
    cd "${srcdir}/${pkgname}"

    cmake -D CMAKE_INSTALL_PREFIX=/usr \
        -D ENABLE_UNIT_TEST=OFF \
        -Wno-author \
        -B build \
        -G Ninja

    ninja -C build
}

package() {
    cd "${srcdir}/${pkgname}"
    DESTDIR="${pkgdir}" ninja -C "${srcdir}"/${pkgname}/build install
    install -Dm644 LICENSE -t ${pkgdir}/usr/share/licenses/${pkgname}/
    install -Dm644 resource/icon/light/scalable/applications-soc.svg ${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg

    install -Dm644 /dev/stdin ${pkgdir}/usr/share/applications/${pkgname}.desktop <<EOF
[Desktop Entry]
Name=${pkgdesc}
Comment=${pkgdesc}
Exec=${pkgname} gui
Terminal=false
Type=Application
StartupNotify=true
Categories=Electronics;Engineering;Science;
Icon=${pkgname}
EOF
}
