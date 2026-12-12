# Maintainer: Thomas Touhey <thomas@touhey.fr>
_pkgname=cahute
pkgname=mingw-w64-$_pkgname
pkgver=0.7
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
b2sums=('d22ab40cff8b3e29cf748e8ade9891d34e0add426ebb161af331f2dc914966b0a7a74b70e5956b62501d2519ce65eafefa3c189492c54030696da08a3207fa95')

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
