# Maintainer: Timur Bagautdinov <mr.bagautdinov14 at gmail dot com>

pkgname="outertale"
pkgver=5.05
pkgrel=1
epoch=1
pkgdesc="Outertale is an open-source game inspired by Undertale by Toby Fox."
url="https://gitgud.io/spacey432/spacetime"
license=("custom")
arch=("x86_64")
options=("!debug")
depends=("bash" "electron")
makedepends=("asar" "yarn")
_commit="54aab8ec781114e612a2e4482f3f5a2a8b1c3c41" # 5.05
source=(
    "$url/-/archive/$_commit/spacetime-master.zip"
    "outertale.desktop"
    "outertale.sh"
)
sha256sums=(
    "3058de060d2087bfe7ec441cd045307578cec25759fc48733b4ad4173d54c72e"
    "0d9e99f5faefc33e19d37c95a3176d2128c73b818547141a69b671b7e3059058"
    "bf0de08cb414d9e8c1b668d8add0e7ad33b4114d4d1c3777a301623be6c3dde8"
)

build() {
    cd "$srcdir/spacetime-$_commit"
    if [ ! -d "node_modules" ]; then yarn install; fi

    rm -rf "app/dist/assets"
    yarn build-assets &
    rm -rf "app/code"
    yarn build-types

    cd "app/dist"
    rm -rf asar
    mkdir asar
    cp -r assets ../code ../index.js ../package.json ../preload.js ../spacetime.js ../icon.png asar
    asar pack asar app.asar
}

package() {
    install -d "$pkgdir/usr/bin/"
    install -d "$pkgdir/usr/share/pixmaps/"
    install -d "$pkgdir/usr/share/applications/"
    install -d "$pkgdir/usr/share/$pkgname"

    # Game
    install -m 644 "$srcdir/spacetime-$_commit/app/dist/app.asar" "$pkgdir/usr/share/$pkgname/app.asar"

    # Shell script
    install -m 755 "$srcdir/outertale.sh" "$pkgdir/usr/bin/outertale"

    # Icon
    install -m 644 "$srcdir/spacetime-$_commit/app/icon.png" "$pkgdir/usr/share/pixmaps/$pkgname.png"

    # XDG file
    install -m 644 "$srcdir/outertale.desktop" "$pkgdir/usr/share/applications/outertale.desktop"
}
