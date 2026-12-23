# Maintainer: Alexandre Bury <alexandre.bury@gmail.com>
#
# The Landlock confiner, packaged on its own because both the server and the
# worker need it and pacman refuses to install two packages that ship the same
# path -- identical contents are no exemption. A shared dependency is the
# idiomatic answer to one file two packages need.
#
# It confines the places AURCache executes a PKGBUILD: the server sources one
# to parse it, and makechrootpkg runs two hooks outside the chroot.

pkgname=aurcache-sandbox
pkgver=0.7.0
pkgrel=1
pkgdesc="Landlock sandbox used by AURCache to confine PKGBUILD execution"
arch=(x86_64 aarch64 armv7h)
url="https://github.com/Lukas-Heiligenbrunner/AURCache"
license=(MIT)
depends=(gcc-libs)
makedepends=(cargo git)
# See the aurcache-worker PKGBUILD: !lto is load-bearing for the vendored C in
# aws-lc-sys and ring, and !strip because cargo does the stripping.
options=(!strip !lto !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgname-v$pkgver.tar.gz")
sha256sums=('c1b0b75645bb03bd10ee35e10e14706e420bca7e15a1626b1e678870365e7f4d')

_srcdir="AURCache-$pkgname-v$pkgver"

prepare() {
    cd "$_srcdir/backend"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked
}

build() {
    source "$srcdir/$_srcdir/packaging/common.sh"
    cd "$_srcdir/backend"
    _aurcache_cargo_build -p aurcache-sandbox
}

package() {
    source "$srcdir/$_srcdir/packaging/common.sh"
    cd "$_srcdir"
    packaging/install-files.sh sandbox "$pkgdir" "$PWD" "backend/$(_aurcache_release_dir)"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
