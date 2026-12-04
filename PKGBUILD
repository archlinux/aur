# Maintainer: aeneby <aaron (at) sowry (dot) nz>

pkgname=beansprout
pkgver=1.3.0
pkgrel=1
pkgdesc="A DWM-style tiling window manager with built-in wallpaper and a clock/bar"
arch=(x86_64)
url="https://codeberg.org/beansprout/beansprout"
license=(0BSD CC-BY-4.0 CC0-1.0 GPL-3.0-only HPND MIT Unlicense)
conflicts=($pkgname-git)
makedepends=(scdoc tllist wayland-protocols zig)
depends=(fcft wayland libxkbcommon pixman)
source=("https://codeberg.org/beansprout/beansprout/archive/v${pkgver}.tar.gz")
sha256sums=('46906bb1fb5bda39e9185a57e5f9c1a0df6768aebc94ae923c3d5c6fd77a47af')

build() {
    cd "$srcdir/$pkgname"
    zig build -Doptimize=ReleaseSafe
}

package() {
    depends+=(river)
    cd "$srcdir/$pkgname"
    DESTDIR="$pkgdir" zig build -Doptimize=ReleaseSafe install
    install -m644 -Dt "$pkgdir/usr/share/licenses/$pkgname" LICENSES/*
    install -m644 -Dt "$pkgdir/usr/share/doc/$pkgname/examples" examples/config.kdl
}
