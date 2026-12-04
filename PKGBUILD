# Maintainer: Eisuke Kawashima <e DOT kawaschima+archlinux AT gmail DOT com>
# Contributor: Wu Junyu <wu DOT junyu DOT aur AT outlook DOT com>

pkgname=mopac
pkgver=23.2.6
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
sha256sums=('55aa6e48856ab6373eaa45ace3ce04db6a831f8e0800ba158e87ab98d9b9cfa4')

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
