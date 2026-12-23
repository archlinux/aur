# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="libcoraza"
pkgver=1.9.0
pkgrel=1
pkgdesc="OWASP Coraza C connector"
arch=("x86_64" "aarch64")
url="https://github.com/corazawaf/libcoraza"
license=("Apache-2.0")
depends=("glibc")
makedepends=("go")
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('dab7a3e46349ce82f688b3cea032d7c2a1efdbf7681edfa4f01988600af567b3')

build(){
 cd "$pkgname-$pkgver"
 export CGO_CPPFLAGS="$CPPFLAGS"
 export CGO_CFLAGS="$CFLAGS"
 export CGO_CXXFLAGS="$CXXFLAGS"
 export CGO_LDFLAGS="$LDFLAGS"
 export GOFLAGS="-trimpath -mod=readonly -modcacherw"
 ./build.sh
 ./configure --prefix=/usr
 make
}

package(){
 cd "$pkgname-$pkgver"
 make DESTDIR="$pkgdir" install
}
