# Maintainer: Aliorpse <https://github.com/Aliorpse/wetype-linux>

_pkgname=wetype-linux
pkgname=wetype-linux-ibus-git
pkgver=0.1.0.r0.g7e878a4
pkgrel=1
pkgdesc='Linux IBus frontend and Wine compatibility layer for Tencent WeType'
arch=('x86_64')
url='https://github.com/Aliorpse/wetype-linux'
license=('MIT')
depends=('ibus' 'wine')
makedepends=('7zip' 'curl' 'git' 'mingw-w64-gcc' 'pkgconf' 'rustup')
provides=('wetype-linux-ibus')
conflicts=('wetype-linux-fcitx5')
options=('!lto' '!debug')
install="${pkgname}.install"
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    (
        set -o pipefail
        git describe --long --tags --abbrev=7 2>/dev/null \
            | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' \
        || printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    )
}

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
