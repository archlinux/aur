# Maintainer: Aliorpse <https://github.com/Aliorpse/wetype-linux>

_pkgname=wetype-linux
pkgname=wetype-linux-ibus
pkgver=0.1.0
pkgrel=1
pkgdesc='Linux IBus frontend and Wine compatibility layer for Tencent WeType'
arch=('x86_64')
url='https://github.com/Aliorpse/wetype-linux'
license=('MIT')
depends=('ibus' 'wine')
makedepends=('7zip' 'curl' 'git' 'mingw-w64-gcc' 'pkgconf' 'rustup')
conflicts=('wetype-linux-ibus-git' 'wetype-linux-fcitx5')
options=('!lto' '!debug')
install="${pkgname}.install"
source=("${_pkgname}::git+${url}.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
    cd "$_pkgname"
    unset RUSTUP_TOOLCHAIN
    export CARGO_TARGET_DIR="$srcdir/$_pkgname/target"

    cargo install-wetype
    cargo build-backend --locked
    cargo build --locked --release -p wetype-frontend-ibus
}

package() {
    cd "$_pkgname"
    export CARGO_TARGET_DIR="$srcdir/$_pkgname/target"

    DESTDIR="$pkgdir" PREFIX=/usr LICENSE_NAME="$pkgname" ./scripts/install.sh
}
