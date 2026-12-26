# Maintainer: cargabsj175 <cargabsj175 at gmail dot com>
pkgname=jzintvimgui
pkgver=3.0.5
pkgrel=1
pkgdesc="A cross-platform GUI for jzIntv"
arch=('x86_64')
url="https://github.com/jenergy/jzIntvImGui"
license=('MIT')
depends=(
    'libgl'
    'sdl2'
)
makedepends=(
    'git'
    'cmake'
)
provides=("$pkgname")
conflicts=("$pkgname")
source=(
    "git+https://github.com/jenergy/jzIntvImGui.git#tag=$pkgver"
    "jzintvimgui.desktop"
    "jzintvimgui"
)
sha256sums=('SKIP'
            'e55d22264acf170659d045821820b500bf8d3569161a34c67adfd67876bacd0f'
            '262c791e75486736c97c7ae11132a67a4ecc399037b106a4c88cb6120f0b0803')

pkgver() {
    cd jzIntvImGui
    git describe --tags | sed 's/^v//;s/-/+/g'
}

build() {
    cd jzIntvImGui
    cmake -S app/src/main/cpp -B build -DCMAKE_BUILD_TYPE=Release
    make -C build -j"$(nproc)"
}

package() {
    cd jzIntvImGui
    install -Dm755 build/jzIntvImGui "$pkgdir/usr/lib/jzintvimgui/jzIntvImGui"
    install -dm755 "$pkgdir/usr/lib/jzintvimgui/resources"
    cp -a app/bin/resources/. "$pkgdir/usr/lib/jzintvimgui/resources/"
    install -Dm644 app/bin/jzIntvImGui.default.ini "$pkgdir/usr/lib/jzintvimgui/jzIntvImGui.default.ini"
    install -Dm755 "$srcdir/jzintvimgui" "$pkgdir/usr/bin/jzIntvImGui"
    install -Dm644 app/src/main/ic_launcher-playstore.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/jzIntvImGui.png"
    install -Dm644 "$srcdir/jzintvimgui.desktop" "$pkgdir/usr/share/applications/jzintvimgui.desktop"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
