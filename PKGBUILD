# Maintainer: Thomas Touhey <thomas@touhey.fr>
_pkgname=cahute
pkgname=mingw-w64-$_pkgname
pkgver=0.8
pkgrel=1
pkgdesc="A toolkit to handle communication and file formats related to CASIO calculators (mingw-w64)"
url="https://cahute.org"
arch=('any')
license=('custom:CeCILL')
depends=('mingw-w64-crt')
makedepends=('mingw-w64-cmake' 'python')
provides=("mingw-w64-cahute")
conflicts=("mingw-w64-cahute")
options=('!buildflags' '!strip')
source=("https://ftp.cahute.org/releases/$_pkgname-$pkgver.tar.gz")
b2sums=('da900f2b3216b0b9a79f52e900b628482545bc2475e1fd0afb23d18730cb9dfb37563f2381782a14b3acbd89955bf695eab580e398a9d25dac7030645f1c191c')

_architectures="i686-w64-mingw32 x86_64-w64-mingw32"

prepare() {
    cd "$_pkgname-$pkgver"
}

build() {
    for _arch in ${_architectures}; do
        ${_arch}-cmake -S $_pkgname-${pkgver} -B build/${_arch} \
            -DCMAKE_BUILD_TYPE=Release \
            -DCMAKE_INSTALL_PREFIX=/usr/${_arch} \
            -DCAHUTE_CLI=OFF

        cmake --build build/${_arch}
    done
}

package() {
    for _arch in ${_architectures}; do
        DESTDIR="$pkgdir" cmake --install build/${_arch} --strip
    done

    install -Dm644 "$_pkgname-$pkgver/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
