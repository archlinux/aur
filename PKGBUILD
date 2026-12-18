# Maintainer: kekmacska

pkgname=svt-av1-tritium-git
pkgver=4.3.1.r5753.g93f762311
pkgrel=1
pkgdesc="SVT-AV1-Tritium is a fork of SVT-AV1-HDR with PSYEX + Essential features"
arch=('x86_64')
url="https://github.com/Uranite/svt-av1-tritium"
license=('BSD-3-Clause-Clear')
depends=('libdovi' 'libhdr10plus-rs-git')
makedepends=('git' 'clang' 'ninja' 'cmake' 'nasm') # clang is recommended, but will compile with gcc too
conflicts=(
  'svt-av1'
  'svt-av1-hdr-git'
  'svt-av1-essential-git'
  'svt-av1-psy-git'
  'svt-av1-psyex-git'
  'svt-av1-hdr10plus-git'
  'svt-av1-bluesword-git'
)
provides=("svt-av1" "svt-av1=$pkgver" "SvtAv1EncApp" "libSvtAv1Enc.so")

source=(
  "$pkgname::git+$url"
  "SvtAv1Enc.pc"
)
sha256sums=('SKIP' '376182aad9bdae7e0f1df2f6248078626646cb9e4d30626a3571662502c32de7')

pkgver() {
    cd "$srcdir/$pkgname"

    local version commits commit

    version=$(sed -n \
        's/.*project(svt-av1 VERSION \([0-9.]*\).*/\1/p' \
        CMakeLists.txt | head -1)

    commits=$(git rev-list --count HEAD)
    commit=$(git rev-parse --short=9 HEAD)

    printf '%s.r%s.g%s\n' "$version" "$commits" "$commit"
}

prepare() {
  cd "$pkgname"
  # https://github.com/Uranite/svt-av1-tritium/blob/main/README.md first paragraph
  git fetch --all
  git reset --hard origin/main
}

build() {
  cd "$pkgname/Build/linux"

    BASE_CFLAGS="-O3 -march=native -mtune=native \
    -falign-functions=32 -falign-loops=32 \
    -fno-math-errno -fno-trapping-math \
    -fno-semantic-interposition \
    -fomit-frame-pointer -fno-plt \
    -pipe -flto -Wall -Wno-unused \
    -fstrict-aliasing -fno-rtti -fno-exceptions \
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

  sh build.sh \
    --asm=nasm \
    --enable-dovi \
    --enable-hdr10plus \
    --enable-pgo \
    --shared \
    --native \
    --gen=Ninja \
    --jobs="$(nproc)" \
    --release
}

package() {
    cd "$pkgname"

    # Install binary
    install -Dm755 \
        "Bin/Release/SvtAv1EncApp" \
        "$pkgdir/usr/bin/SvtAv1EncApp"

    # Install shared libraries
    install -d "$pkgdir/usr/lib"
    cp -a Bin/Release/*.so* "$pkgdir/usr/lib/"

    # Install headers (needed for FFmpeg)
    install -d "$pkgdir/usr/include/svt-av1"
    install -m644 Source/API/*.h \
        "$pkgdir/usr/include/svt-av1/"

    # Install pkg-config file
    install -Dm644 \
        "$srcdir/SvtAv1Enc.pc" \
        "$pkgdir/usr/lib/pkgconfig/SvtAv1Enc.pc"

    # License
    install -Dm644 \
        LICENSE.md \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
