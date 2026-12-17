# Maintainer: André Kugland <kugland@gmail.com>

_pkgname=neocities-deploy
pkgname=$_pkgname-git
pkgdesc='Command-line tool for deploying your Neocities site'
url="https://github.com/kugland/$_pkgname"
pkgver=0.2.0.r0.g8f3ae393
pkgrel=1
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
source=("$_pkgname::git+${url}#branch=master")
sha256sums=('SKIP')
depends=(glibc libgcc)
makedepends=(cargo git)
license=('GPL-3.0-or-later')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=(!lto !debug)

prepare() {
    cd "$srcdir/$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$srcdir/$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --release --all-features --frozen
}

check() {
    cd "$srcdir/$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --all-features --frozen
}

package() {
    cd "$srcdir/$_pkgname"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$_pkgname"
    install -Dm0644 -t "$pkgdir/usr/share/doc/$_pkgname/" README.md
}

pkgver() {
    cd "$srcdir/$_pkgname"
    git describe --long --tags --abbrev=8 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}
