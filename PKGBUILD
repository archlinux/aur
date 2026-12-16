# Maintainer: Simon Repp <simon@fdpl.io>

arch=('aarch64' 'x86_64')
conflicts=('hyper8' 'hyper8-bin')
depends=('ffmpeg')
license=('AGPL3')
makedepends=('cargo' 'cmake' 'git')
options=('!lto')
pkgdesc='A static site generator for video publishing'
pkgname=hyper8-cli
pkgrel=1
pkgver=1.2.1
provides=('hyper8')
sha256sums=('1f3b2fd79143ce848875953f3444e74297e2644e6926597051d8a37203e91534')
url='https://hyper8.org'

source=("hyper8-${pkgver}.tar.gz::https://codeberg.org/simonrepp/hyper8/archive/${pkgver}.tar.gz")

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cd "$srcdir/hyper8"
    cargo build --locked --offline --package hyper8-cli --release
}

package() {
    mkdir -p "$pkgdir/usr/bin"
    install -Dm755 "$srcdir/hyper8/target/release/hyper8-cli" "$pkgdir/usr/bin/hyper8"
}

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "$srcdir/hyper8"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}
