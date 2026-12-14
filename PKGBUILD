# Maintainer: Alexander Björk <aur.operator320@passmail.net>
pkgname=sisr
pkgver=0.6.2
pkgrel=1
_sdl_commit=ea3042350d3aac4b83ae83047185ba703d8f0a5c
pkgdesc="Steam Input System Redirector"
arch=('x86_64')
url="https://github.com/Alia5/SISR"
license=('GPL-3.0-or-later')
depends=('webkitgtk-6.0' 'gtk4' 'glib2' 'glibc' 'libx11' 'libxext' 'wayland' 'viiper')
makedepends=('go' 'cmake' 'ninja' 'npm' 'pkgconf' 'libxrandr' 'libxcursor' 'libxfixes' 'libxi' 'libxss' 'libxtst' 'libxkbcommon')
provides=('sisr')
conflicts=('sisr-bin' 'sisr-git')
options=('!lto' '!debug')
install=sisr.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "SDL-$_sdl_commit.tar.gz::https://github.com/libsdl-org/SDL/archive/$_sdl_commit.tar.gz"
        "sisr.desktop"
        "sisr.conf"
        "99-sisr.rules"
        "sisr.install")
sha256sums=('52474642ae4dfe6bbaf630407133473303533022ea639926fd97f9a04a40e158'
            '423af9c9bb59406fdb6992436b5bdd48f4f38b7893b8c596924afefc4ac45ec2'
            '1f720fb4555fe2a31ebfc0d1d924e15a144a5d5b90b9dcdfbef85f18d60a8a90'
            '8bd30d12950f630623b954da8caee6198d89f03d7ba16a25a0e8e96624b7a559'
            'e6484bcff94b3b10464e6bd69f6f75809382b0332db7008a6cfab06d18f5e829'
            '2e3e2d04ba1712b1ce2e3ad22369b9817509c04eab4a8336316a87b52c0f93e3')

prepare() {
    cd "SISR-$pkgver"

    rm -rf deps/SDL
    ln -s "$srcdir/SDL-$_sdl_commit" deps/SDL

    export GOPATH="$srcdir/gopath"
    export GOFLAGS="-modcacherw"
    go mod download

    (
        cd cefpayloads
        npm ci
        npm run gen:openapi
    )

    (
        cd UI
        npm ci
        npm run gen:openapi
    )
}

build() {
    cd "SISR-$pkgver"

    cmake -S deps/SDL -B deps/SDL/build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DSDL_TEST_LIBRARY=OFF \
        -DSDL_TESTS=OFF \
        -DSDL_INSTALL_TESTS=OFF
    cmake --build deps/SDL/build
    mkdir -p deps/SDL/build/lib
    find deps/SDL/build -maxdepth 1 \( -name '*.so*' -o -name '*.a' \) -exec cp -a {} deps/SDL/build/lib/ \;

    (
        cd cefpayloads
        npm run build
    )

    (
        cd UI
        PUBLIC_DEV=0 PUBLIC_LOG_LEVEL=info npm run build
    )

    export CGO_ENABLED=1
    export CGO_LDFLAGS="${CGO_LDFLAGS:+$CGO_LDFLAGS }-Wl,-rpath,/usr/lib/sisr"
    export GOPATH="$srcdir/gopath"
    export GOFLAGS="-trimpath -mod=readonly -modcacherw"
    mkdir -p dist
    go build \
        -ldflags "-s -w -X github.com/Alia5/SISR/meta.Version=v$pkgver -X github.com/Alia5/SISR/meta.Commit=5cfde20" \
        -o dist/SISR ./cmd/sisr
}

package() {
    cd "$srcdir"

    install -Dm755 "SISR-$pkgver/dist/SISR" "$pkgdir/usr/bin/sisr"
    install -dm755 "$pkgdir/usr/lib/sisr"
    find "SISR-$pkgver/deps/SDL/build/lib" -maxdepth 1 -name 'libSDL3.so*' -exec cp -a --no-preserve=ownership {} "$pkgdir/usr/lib/sisr/" \;

    install -Dm644 "sisr.desktop" "$pkgdir/usr/share/applications/sisr.desktop"
    install -Dm644 "sisr.conf" "$pkgdir/usr/lib/modules-load.d/sisr.conf"
    install -Dm644 "99-sisr.rules" "$pkgdir/usr/lib/udev/rules.d/99-sisr.rules"
    install -Dm644 "SISR-$pkgver/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
