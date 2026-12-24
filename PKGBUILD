# Maintainer: Casper <casper@codemu.ch>

pkgname=imvr-git
_pkgname=imvr
pkgver=r249.95157b8
pkgrel=1
pkgdesc='Image viewer for Wayland'
arch=('x86_64')
url='https://github.com/cmvanb/imvr'
license=('MIT')
depends=('glibc' 'libgcc' 'libheif' 'libxkbcommon')
makedepends=('cargo' 'git')
checkdepends=('ttf-font')
optdepends=('fontconfig: faster overlay font lookup')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$_pkgname"
    install -Dm755 -t "$pkgdir/usr/bin" target/release/imvr target/release/imvr-msg
    install -Dm644 -t "$pkgdir/usr/share/applications" dist/imvr.desktop
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/docs" docs/*.md
}
