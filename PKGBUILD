# Maintainer: wsmajt <kacpermusz@gmail.com>
pkgname=opentracker-cli
pkgver=1.6.2
pkgrel=1
_version=1.6.2
pkgdesc="CLI for tracking AI provider usage limits"
arch=('x86_64' 'aarch64')
url="https://github.com/wsmajt/opentracker"
license=('MIT')
makedepends=('go')
provides=('opentracker')
conflicts=('opentracker')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$_version.tar.gz")
sha256sums=('21cd97725cf752ae64841961f1ea92051a67c31ac4527c72f74d04a3051a26a2')

build() {
    cd "opentracker-$_version"
    make build VERSION="$_version"
}

package() {
    cd "opentracker-$_version"
    make install DESTDIR="$pkgdir" PREFIX=/usr
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
