# Maintainer: Bun Bun <bun.bun@tuta.io>

pkgname=asciigears-git
pkgver=r1.ef73b5f
pkgrel=1
pkgdesc='glxgears running in your terminal'
arch=('x86_64')
url='https://git.bun.root.sx/bun/asciigears'
license=('MIT')
makedepends=('cargo' 'git')
provides=('asciigears')
conflicts=('asciigears')
source=("${pkgname%-git}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/${pkgname%-git}"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$srcdir/${pkgname%-git}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$srcdir/${pkgname%-git}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "$srcdir/${pkgname%-git}"
    install -Dm755 "target/release/${pkgname%-git}" "$pkgdir/usr/bin/${pkgname%-git}"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
