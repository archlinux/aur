# Maintainer: kekmacska

_gitname=Gridline
pkgname=gridline-git
pkgver=0
pkgrel=1
pkgdesc='A free, open source music workstation built around the grid'
arch=('x86_64')
license=('GPL-3.0')
url='https://lolitemaultes.com/gridline/'
source=("git+https://github.com/lolitemaultes/Gridline.git" "systemlibs.patch")
depends=(rubberband fftw libsamplerate libjuice sdl2-compat rtmidi libglvnd)
makedepends=(cmake git svgo oxipng vst3sdk ft2-clone dr_libs-git clap xmlstarlet minhtml jq)
provides=(${pkgname%-*})
sha256sums=('SKIP'
            '03e68fde83f5af52c78a0f0424817ec871908206bf163a91076002c383c1f40a')

pkgver() {
    cd $_gitname
    git describe --long --tags | sed -r 's/([^-]*-g)/r\1/;s/-/./g;s/v//g'
}

prepare() {
    cd $_gitname
    rm -rf third_party/{vst3,rubberband,rtmidi,nanosvg,lv2,libjuice,ft2-clone,dr_libs,clap}
    LC_ALL=C patch -Np1 -i "$srcdir/systemlibs.patch"
}

build() {
    cd $_gitname

    BASE_CFLAGS="-O3 -march=native -mtune=native \
    -falign-functions=32 -falign-loops=32 \
    -fno-math-errno -fno-trapping-math \
    -fno-semantic-interposition \
    -fomit-frame-pointer -fno-plt \
    -pipe -flto -Wall -Wno-unused \
    -fstrict-aliasing \
    -fmerge-all-constants -ffunction-sections \
    -fdata-sections -fvisibility=hidden \
    -ftrivial-auto-var-init=zero \
    -fstack-protector-strong -fstack-clash-protection -fcf-protection \
    -fstrict-flex-arrays=3 \
    -Wp,-D_FORTIFY_SOURCE=3"

    # C++ flags
    BASE_CXXFLAGS="$BASE_CFLAGS"

    # Complete linker hardening
    BASE_LDFLAGS="-Wl,--icf=safe -Wl,--gc-sections -Wl,-O3 -Wl,-z,relro -Wl,-z,now -Wl,-z,noexecstack -Wl,-z,separate-code -flto -fno-plt"

    # Clang-only flags
    CLANG_EXTRA_CFLAGS="-fstrict-vtable-pointers -fno-asynchronous-unwind-tables"
    CLANG_EXTRA_CXXFLAGS="-fstrict-vtable-pointers"
    CLANG_EXTRA_LDFLAGS="-fuse-ld=lld"

    # Detect compiler
    if command -v clang >/dev/null 2>&1; then
        export CC=clang
        export CXX=clang++
        export AR=llvm-ar
        export RANLIB=llvm-ranlib
        export CFLAGS="$BASE_CFLAGS $CLANG_EXTRA_CFLAGS"
        export CXXFLAGS="$BASE_CXXFLAGS $CLANG_EXTRA_CXXFLAGS"
        export LDFLAGS="$BASE_LDFLAGS $CLANG_EXTRA_LDFLAGS"
    else
        export CC=gcc
        export CXX=g++
        export CFLAGS="$BASE_CFLAGS"
        export CXXFLAGS="$BASE_CXXFLAGS"
        export LDFLAGS="$BASE_LDFLAGS"
    fi

    cmake -B build -S . -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr

    cmake --build build --parallel "$(( ($(nproc) + 1) / 2 ))"
}

check() {
    cd $_gitname/build

    ctest --output-on-failure --timeout 60 || true
}

package() {
    cd "$_gitname"

    DESTDIR="$pkgdir" cmake --install build

    # minify assets
    # xml
    minify_xml() {
        local file="$1"
        local tmp

        tmp=$(mktemp "${file}.XXXXXX") || return 1

        if ! (
            set -o pipefail
            xmlstarlet ed -d '//comment()' "$file" |
                xmllint --noblanks --pretty 0 - > "$tmp"
        ); then
            rm -f -- "$tmp"
            return 1
        fi

        chmod --reference="$file" "$tmp" &&
            mv -f -- "$tmp" "$file"
    }

    while IFS= read -r -d '' file; do
        minify_xml "$file"
        xmllint --noout "$file"
    done < <(find "$pkgdir" -type f -name '*.xml' -print0)

    find "$pkgdir" -type f -path '*/metainfo/*.xml' \
        -exec appstreamcli validate {} \;

    # html
    while IFS= read -r -d '' file; do
        tmp="${file}.min"
        minhtml --output "$tmp" "$file" &&
            mv -f -- "$tmp" "$file"
    done < <(find "$pkgdir/usr/share" -type f -name 'rust-library-licences.html' -print0)

    # json
    while IFS= read -r -d '' file; do
        tmp="${file}.tmp"
        jq -c . "$file" > "$tmp" &&
            mv -f -- "$tmp" "$file"
    done < <(find "$pkgdir/usr/share" -type f -name '*.json' -print0)

    # images
    svgo "$pkgdir" -r --multipass
    oxipng -o max -r -p -s -v -t "$(nproc)" -z --zi 100 --ziwi 10 --brute-level 5 --brute-lines 16 "$pkgdir"
}
