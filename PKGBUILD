# Maintainer: reakjra <reakjra@proton.me>
pkgname=mitsuki-git
_pkgname=mitsuki
pkgver=r854.840f65c
pkgrel=1
pkgdesc='Qt/QML based wine apps launcher for Linux (development version)'
arch=('x86_64')
url='https://github.com/mitsuki-launcher/mitsuki'
license=('GPL-3.0-or-later')
options=('!lto' '!strip')
provides=("$_pkgname")
conflicts=("$_pkgname" 'omikuji')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-imageformats' 'qt6-multimedia')
makedepends=('rust' 'cargo' 'pkgconf' 'cmake' 'git' 'protobuf' 'qt6-shadertools' 'qt6-tools')
source=("$_pkgname::git+https://github.com/mitsuki-launcher/mitsuki.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname"
    export CARGO_HOME="$srcdir/.cargo"
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$_pkgname"
    export CARGO_HOME="$srcdir/.cargo"
    unset CFLAGS LTOFLAGS
    export CXXFLAGS="-Wno-sfinae-incomplete"
    cargo build --release --frozen
}

package() {
    cd "$_pkgname"

    install -Dm755 "target/release/mitsuki" "$pkgdir/usr/bin/mitsuki"

    install -Dm644 "crates/mitsuki/qml/icons/app.png" \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/io.github.reakjra.mitsuki.png"

    sed "s|@EXEC_PATH@|/usr/bin/mitsuki|" packaging/io.github.reakjra.mitsuki.desktop.in > io.github.reakjra.mitsuki.desktop
    install -Dm644 io.github.reakjra.mitsuki.desktop "$pkgdir/usr/share/applications/io.github.reakjra.mitsuki.desktop"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
