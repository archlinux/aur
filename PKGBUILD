# Maintainer: Eisuke Kawashima <e DOT kawaschima+archlinux AT gmail DOT com>
# Contributor: Wu Junyu <wu DOT junyu DOT aur AT outlook DOT com>

pkgname=mopac
pkgver=23.3.1
pkgrel=1
pkgdesc='Molecular Orbital PACkage'
arch=(x86_64)
url='https://github.com/openmopac/mopac'
license=(Apache-2.0)
depends=(blas lapack)
makedepends=(cmake gcc-fortran python python-numpy)
provides=(mopac)
replaces=(mopac7)
conflicts=(mopac7)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('59e498a80363071699ab106932121651b0217dd5b8a5d229471a720032c7a1c9')

build(){
    cd "$pkgname-$pkgver"
    # if FFLAGS is not set, enable -O2 optimization
    if ! [[ -v FFLAGS ]]; then
      FFLAGS=-O2
    fi
    local options=(
      -DCMAKE_BUILD_TYPE=None
      -DCMAKE_INSTALL_PREFIX=/usr
      -DCMAKE_SKIP_INSTALL_RPATH=TRUE
      -DF2003_INTRINSICS=TRUE
    )
    cmake -S. -Bbuild "${options[@]}"
    cmake --build build
}

check(){
    cd "$pkgname-$pkgver"
    ctest --test-dir build --output-on-failure
}

package(){
    cd "$pkgname-$pkgver"
    cmake --install build --prefix "$pkgdir/usr/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
