# Maintainer: futpib <futpib@gmail.com>

pkgname=ftlc-git
pkgver=0.4.25.r0.g9100b97
pkgrel=1
pkgdesc='FTLC is a fast C23 and C++23 compiler with its own runtime and library.'
arch=('x86_64')
url='https://github.com/rysana-os/ftlc'
license=('MIT' 'Apache-2.0 WITH LLVM-exception')
makedepends=('git')
provides=("ftlc=$pkgver")
conflicts=('ftlc')
options=('!strip' '!debug')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/ftlc"
    git describe --tags --long --match '[0-9]*' | sed -E 's/-([0-9]+)-g/.r\1.g/;s/-/./g'
}

_self_host() {
    local stage=$1
    local flags=(-std=c++23 -O3 -Wall -Wextra -Wno-unused-parameter -Isrc -Ibuild/gen)
    if (( stage >= 2 )); then
        flags+=("-DFTLC_RTMEMO_IMAGE=$(sha256sum build/gen/rtmemo.inc | cut -d' ' -f1)")
    fi
    FTLC_NOCACHE=1 "build/stage$((stage - 1))" "${flags[@]}" src/unity.cpp -static -o "build/stage$stage"
}

build() {
    cd "$srcdir/ftlc"
    local src opt n=0
    mkdir -p build/gen

    # Bootstrap the generators and first compiler with GCC from base-devel.
    g++ -std=c++23 -O2 src/tools/mkembed.cpp -o build/mkembed
    build/mkembed src build/gen
    g++ -std=c++23 -O1 -Isrc -Ibuild/gen src/tools/mkimage.cpp -o build/mkimage
    build/mkimage build/gen/libimage.bin build/gen/libimage_embed.cpp
    g++ -std=c++23 -O0 -w -Isrc -Ibuild/gen src/unity.cpp -o build/stage0
    _self_host 1

    # Record the precompiled runtime shipped in upstream releases.
    rm -rf build/rtmemo
    for src in src/tools/train/*.{c,cpp}; do
        for opt in -O0 -O3; do
            mkdir -p "build/rtmemo/$((++n))"
            (cd build/rtmemo && FTLC_RTMEMO_RECORD="$PWD/$n" FTLC_NOCACHE=1 \
                ../stage1 "$opt" "../../$src" -o /dev/null)
        done
    done
    build/mkembed --rtmemo build/rtmemo build/gen
    _self_host 2
}

check() {
    cd "$srcdir/ftlc"
    _self_host 3
    cmp build/stage2 build/stage3
}

package() {
    cd "$srcdir/ftlc"
    install -Dm755 build/stage2 "$pkgdir/usr/bin/ftlc"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE docs/apache-2.0.txt
}
