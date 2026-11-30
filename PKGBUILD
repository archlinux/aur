# Maintainer: steffeno <steffeno dash etc at protonmail dot com>
_pkgname=ly
pkgname="$_pkgname"-git
pkgver=1.4.0.r6.g864f5f2
pkgrel=1
pkgdesc="TUI display manager"
arch=(i686 x86_64 aarch64)
url="https://codeberg.org/fairyglade/ly.git"
license=('WTFPL')
depends=(pam)
makedepends=('zig>=0.17' git libxcb)
optdepends=('xorg-xauth: for X server sessions' 'durdraw: for animations')
conflicts=(ly)
provides=(ly)
backup=(etc/"$_pkgname"/{config.lua,config.ini,setup.sh})
source=("git+$url")

md5sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "$_pkgname"
    ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" \
    zig build \
        --cache-dir "$srcdir/zig-cache" \
        -Doptimize=ReleaseSafe \
        -Dcpu=baseline
}

package() {
    cd "$_pkgname"
    ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" \
    zig build installexe \
        --cache-dir "$srcdir/zig-cache" \
        -Ddest_directory="$pkgdir" \
        -Dname="ly-dm" \
        -Dinit_system=systemd

    install -DZ -m644 license.md "$pkgdir/usr/share/licenses/$pkgname/WTFPL"
}
