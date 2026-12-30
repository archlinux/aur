# Maintainer: Ethan Alexander <ethanjalexander@hotmail.ca>

pkgname="wallpiper-cosmic"
pkgver=2.2.1
pkgrel=1
pkgdesc="COSMIC portal for wallpiper"
arch=('x86_64')
url="https://github.com/shdwmtr/wallpiper"
license=('MIT')
depends=('wallpiper' 'wayland' 'libx11' 'libxrandr' 'mesa')
makedepends=('git' 'wayland' 'wayland-protocols' 'libx11' 'libxrandr' 'mesa')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
    cd "$srcdir/$pkgname"
    make build-cosmic
}

package() {
    cd "$srcdir/$pkgname"

    install -Dm755 build/release/wallpiper-portal-cosmic "$pkgdir/usr/lib/wallpiper/wallpiper-portal-cosmic"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
