# Maintainer: Dashie Kattunge
pkgname=lolcat-rust-git
_pkgname=lolcat
pkgver=r20.d001b26
pkgrel=1
pkgdesc="A simple cat utility written in Rust which outputs lols"
url='https://github.com/BlueTufa/lolcat'
arch=('x86_64')
license=('Apache-2.0')
provides=('lolcat')
conflicts=('lolcat')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "$_pkgname"
    install -Dm755 "target/release/lolcat" -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
