# Maintainer: Monjaris <ziyanobruzlu750@gmail.com>
pkgname=edex
pkgver=r28.9431c40
pkgver() {
    cd "$pkgname"
    # Get the latest commit hash from main branch
    # Format: r<commitcount>.<abbrevhash> for versioning
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}
pkgrel=1
pkgdesc="Minimal and easy-to-use GUI text editor written in C++ with raylib"
arch=('x86_64')
url="https://github.com/monjaris/edex"
license=('custom:unlicensed')
depends=('raylib')
makedepends=('gcc')
source=("git+https://github.com/monjaris/edex.git")
sha256sums=('SKIP')

build() {
    cd "$pkgname"
    mkdir -p bin
    g++ $(find src -name "*.cpp") -Iinclude -std=c++20 -O2 \
        -DEDEX_DEFAULT_BUFFER_FONT=\"/usr/share/edex/fonts/JetBrainsMono/JetBrainsMono-Regular.ttf\" \
        -DEDEX_DEFAULT_UI_FONT=\"/usr/share/edex/fonts/InterVariable/InterVariable.ttf\" \
        -lraylib -lGL -lm -lpthread -ldl -lrt \
        -o bin/main
}

package() {
    cd "$pkgname"
    install -Dm755 "bin/main" "$pkgdir/usr/bin/edex-editor"
    install -dm755 "$pkgdir/usr/share/edex/fonts"
    cp -r assets/fonts/. "$pkgdir/usr/share/edex/fonts/"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
