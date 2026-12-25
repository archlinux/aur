pkgname="deshader-git"
pkgver="0.0.0"
pkgdesc="Shader debugging via GLSL code instrumentation"
arch=("amd64" "arm64" "armhf" "i386")
url="https://github.com/OSDVF/deshader"
license=("GPL-3.0-or-later")
maintainer=("OSDVF <o.s.dv.f@seznam.cz>")
depends=(
  "libgtk-3-0 | libgtk-3-0t64"
  "libwebkit2gtk-4.0-37 | libwebkit2gtk-4.1-0"
)
makedepends=(
  "git"
  "binutils"
  "unzip"
  "curl"
  "zip"
  "tar"
  "pkgconf"
  "cmake"
  "ninja-build"
  "libglx-dev"
  "libvulkan1"
  "libwebkit2gtk-4.0-dev | libwebkit2gtk-4.1-dev"
)
provides=("deshader" "deshader-run" "libdeshader.so")
conflicts=("deshader" "deshader-run")
source=(
  "git+https://github.com/OSDVF/deshader.git"
  "deshader.desktop"
  "48.png"
  "256.png"
  "scalable.svg"
)
sha256sums=(
  "SKIP"
  "fba58063082fef9ea30cb88a73ac1877360abcca0cef36859a3ee096528fcd12"
  "00bcebeeb6423504e5b877c398751bfa15df23266131ffe1fb3058e2f1511de4"
  "dd20694f4cc973e44ce5df87a7da166515aa9df6a8045fa13df726980308aa92"
  "067392a62f68bf6354c9fefc34788b9a350f56e19ac899248da1142df7541e4b"
)
external_connection=true

set_build_env() {
    export PATH="$srcdir/dep/bin:$srcdir/vcpkg:$PATH"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/dep/.zig-cache"
    export VCPKG_DEFAULT_BINARY_CACHE_DIR="$srcdir/dep/.vcpkg-cache"
    export VCPKG_DISABLE_METRICS=1
    export CFLAGS=""
    export CXXFLAGS=""
    export CPPFLAGS=""
    export LDFLAGS="-z,itb,-z,shstk"
}

prepare() {
    set_build_env
    cd "$srcdir/deshader" || exit 1

    # check for bun in the path
    if ! command -v bun; then
        curl -fsSL https://bun.sh/install | BUN_INSTALL="$srcdir/dep" bash
    fi

    # check for vcpkg
    if ! command -v vcpkg; then
        git clone https://github.com/microsoft/vcpkg.git "$srcdir/vcpkg"
        cd "$srcdir/vcpkg" || exit 1
        chmod +x ./bootstrap-vcpkg.sh
        ./bootstrap-vcpkg.sh
    fi
}

build_deshader() {
    zig build deshader --release=safe
}

build_launcher() {
    zig build launcher --release=safe
}

build() {
    set_build_env
    cd "$srcdir/deshader" || exit 1

    if ! build_deshader; then # must be run twice to fix the C import
        bash fix_c_import.sh
        echo "Retrying build"
        if ! build_deshader; then # maybe three times
            bash fix_c_import.sh
            echo "Retrying build third time"
            build_deshader
        fi
    fi
    if ! build_launcher; then # must be run twice to fix the C import
        bash fix_c_import.sh
        echo "Retrying launcher build"
        if ! build_launcher; then # maybe three times
            bash fix_c_import.sh
            echo "Retrying launcher build third time"
            build_launcher
        fi
    fi
}

check() {
    set_build_env
    cd "$srcdir/deshader" || exit 1

    local output expected line
    output=$(DESHADER_LIB="$srcdir/deshader/zig-out/lib/libdeshader.so" \
        "$srcdir/deshader/zig-out/bin/deshader-run" --version) || exit 1

    expected=$(git describe --tags --abbrev=0 --exact-match 2>/dev/null || true)
    if [[ ! "$expected" =~ ^[0-9] ]]; then
        expected=$(git rev-parse --short HEAD)
    fi

    for line in $output; do
        if [[ "$line" == "$expected" || "$line" == "r$expected" ]]; then
            echo "Built $expected matches"
            return 0
        fi
    done
    echo "Version $expected does not match $output"
    exit 1
}

package() {
    install -d "$pkgdir/usr/bin"
    install -d "$pkgdir/usr/lib"
    install -d "$pkgdir/usr/share/applications"
    install -d "$pkgdir/usr/share/icons/hicolor/48x48/apps"
    install -d "$pkgdir/usr/share/icons/hicolor/256x256/apps"
    install -d "$pkgdir/usr/share/icons/hicolor/scalable/apps"

    install -m755 "$srcdir/deshader/zig-out/bin/deshader-run" "$pkgdir/usr/bin/deshader-run"
    install -m755 "$srcdir/deshader/zig-out/lib/libdeshader.so" "$pkgdir/usr/lib/libdeshader.so"

    # install headers
    install -d "$pkgdir/usr/include/deshader"
    for h in "$srcdir/deshader/zig-out/include/deshader/"*; do
        install -m644 "$h" "$pkgdir/usr/include/deshader/"
    done

    # install desktop file and icons
    install -m644 "$srcdir/deshader.desktop" "$pkgdir/usr/share/applications/deshader.desktop"
    install -m644 "$srcdir/48.png" "$pkgdir/usr/share/icons/hicolor/48x48/apps/deshader.png"
    install -m644 "$srcdir/256.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/deshader.png"
    install -m644 "$srcdir/scalable.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/deshader.svg"
}
