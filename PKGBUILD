# Maintainer: Groctel <git@taxorubio.com>
# Contributor: Ionut Biru <ibiru@archlinux.org>

_name="libvpx"

# NOTE: Do not update the pkgver! Update the _tag instead to point to the latest
# release's tag and pkgver() will set the version accordingly.
pkgname="lib32-$_name"
pkgver=1.17.0
pkgrel=1
pkgdesc='VP8 and VP9 codec'
arch=(x86_64)
url=https://www.webmproject.org/
license=(custom:BSD)
depends=("$_name")
makedepends=(
    "gcc"
    "git"
    "lib32-gcc-libs"
    "nasm"
)
provides=(libvpx.so)
_tag=82615ff0733cd4063838c352bc2e2ab225f37ade
source=("git+https://chromium.googlesource.com/webm/libvpx#tag=${_tag}")
b2sums=('df306f55209c8761336d9139e9ecfc04a20f68da4fca2a0b8ae2d2318d19af4d46cd5272f2c826f3c492129689ec98f4399942c7e56c61ba02e6696800904ecd')

pkgver() {
    cd "$_name"
    git describe --tags | sed 's/^v//'
}

build() {
    cd "$_name"

    export CC='gcc -m32'
    export CXX='g++ -m32'
    export PKG_CONFIG=i686-pc-linux-gnu-pkg-config

    ./configure \
        --prefix=/usr \
        --libdir=/usr/lib32 \
        --target=x86-linux-gcc \
        --disable-install-bins \
        --disable-install-docs \
        --disable-install-srcs \
        --disable-unit-tests \
        --enable-pic \
        --enable-postproc \
        --enable-runtime-cpu-detect \
        --enable-shared \
        --enable-vp8 \
        --enable-vp9 \
        --enable-vp9-highbitdepth \
        --enable-vp9-temporal-denoising
    make
}

package() {
    cd "$_name"

    make DIST_DIR="${pkgdir}/usr" install
    rm -rf "${pkgdir}"/usr/include

    install -dm 755 "${pkgdir}"/usr/share/licenses
    ln -s libvpx "${pkgdir}"/usr/share/licenses/lib32-libvpx
}
