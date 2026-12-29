# Maintainer: Ateles <mutablethings@riseup.net>
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=gpucc-git
pkgver=r1.15c7fcf
pkgrel=3
pkgdesc='An experimental fully GPU-based C compiler'
arch=('x86_64')
url='https://github.com/kklemon/gpucc'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'cuda')
makedepends=('cuda')
source=("$pkgname::git+$url")
sha256sums=('SKIP')
provides=('gpucc')
conflicts=('gpucc')

pkgver() {
    cd "$pkgname" || exit 1
    #git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
    cd "$srcdir/$pkgname" || exit 1
    # uncomment next line to build on pre sm_75 gpu
    #patch Makefile ../../buildPreTuring.patch
    make -j$(nproc)
}

check() {
    cd "$srcdir/$pkgname" || exit 1
    # uncomment next line to build on pre sm_75 gpu
    # return
    make test
}

package() {
    cd "$srcdir/$pkgname" || exit 1
    install -Dm755 'build/gpucc' "$pkgdir/usr/bin/gpucc"
    install -Dm644 'LICENSE'     "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
