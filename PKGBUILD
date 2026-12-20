# Maintainer: André Kugland <kugland@gmail.com>

_pkgname=bip39
pkgname=$_pkgname-git
pkgdesc='Command-line tool to generate BIP-0039 mnemonic phrases'
url="https://github.com/kugland/$_pkgname"
pkgver=0.3.1.r0.g2890e81
pkgrel=1
arch=('x86_64' 'aarch64')
source=("$_pkgname::git+${url}#branch=master")
sha256sums=('SKIP')
depends=(glibc libsodium)
# CUnit is needed at configure time: meson.build always declares the tests
makedepends=(cunit git meson)
license=('MIT')
provides=("$_pkgname")
conflicts=("$_pkgname")

pkgver() {
    cd "$srcdir/$_pkgname"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    arch-meson "$_pkgname" build
    meson compile -C build
}

check() {
    meson test -C build --print-errorlogs
}

package() {
    meson install -C build --destdir "$pkgdir"
    cd "$srcdir/$_pkgname"
    install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
    install -Dm0644 -t "$pkgdir/usr/share/doc/$_pkgname/" README.md
}
