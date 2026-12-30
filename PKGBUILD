# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=gadak-desktop
_pkgname=gadak
pkgver=0.26.0
pkgrel=1
pkgdesc='Desktop app for gadak, a local SQLite mirror of Jira and Confluence'
arch=('x86_64' 'aarch64')
url='https://github.com/midagedev/gadak'
license=('Apache-2.0')
depends=('gadak' 'glib2' 'glibc' 'gtk4' 'hicolor-icon-theme' 'libsoup3' 'libx11' 'webkitgtk-6.0')
makedepends=('go' 'imagemagick' 'nodejs' 'npm')
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'gadak.desktop'
        'hide-menu-bar.patch')
b2sums=('4adda22e239fa933c14eb81227f3b49f2ee8680b2428ed0c522256f5bb9b73e4a4ff3704130ef0b4969ad8a633f2d74a140b4a0d8e2d1e1820dcafb3adda8cf2'
        '5b2f0e6abb4a5bee2b0d4dbfb7429a0d9c063bf4f4ef555d6836ee5ef9591e5a8d8a34865e9a41697921ed299907b675b3e0118a2d2c97d257c2cac9908e83e0'
        '9ff04b76bb07453b8bbeb9c0f80322c487adce057da848d97ff3e4cf42d313a680c00439e1bcd5fbb83c872371ebead8ba40ed55d1379f19f17d50b3b1ae155a')

prepare() {
    cd "$_pkgname-$pkgver"
    patch -Np1 -i "$srcdir/hide-menu-bar.patch"
    export npm_config_cache="$srcdir/npm-cache"
    npm ci --no-audit --no-fund
    npm ci --no-audit --no-fund --prefix mobile
    cd desktop
    go mod download -modcacherw
}

build() {
    cd "$_pkgname-$pkgver"

    # Both bundles are embedded in the binary: the web UI and the phone UI at /m/
    npm run build
    make phone

    for size in 256 512; do
        magick docs/media/logo.png -resize "${size}x${size}" "$srcdir/gadak-$size.png"
    done

    export CGO_ENABLED=1
    export CGO_CPPFLAGS="$CPPFLAGS"
    export CGO_CFLAGS="$CFLAGS"
    export CGO_CXXFLAGS="$CXXFLAGS"
    export CGO_LDFLAGS="$LDFLAGS"
    export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
    cd desktop
    go build -tags desktop,production \
        -ldflags "-linkmode=external -X main.appVersion=$pkgver" -o gadak-desktop .
}

check() {
    cd "$_pkgname-$pkgver/desktop"
    # Some tests locate sources by their build path, which -trimpath removes
    export GOFLAGS='-mod=readonly -modcacherw'
    # Expects a Raycast entry, which is only offered on macOS
    go test -skip '^TestIntegrationsGETOrderAndDetect$' ./...
}

package() {
    cd "$_pkgname-$pkgver"
    install -Dm755 desktop/gadak-desktop -t "$pkgdir/usr/bin"
    install -Dm644 "$srcdir/gadak.desktop" -t "$pkgdir/usr/share/applications"
    for size in 256 512; do
        install -Dm644 "$srcdir/gadak-$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/gadak.png"
    done
    install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
