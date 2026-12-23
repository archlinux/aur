# Maintainer: Cheek <81954613+milkyicedtea at users dot noreply dot github dot com>
# Published to the AUR by .github/workflows/aur.yml.
pkgname=mldy
pkgver=1.3.2
pkgrel=1
pkgdesc="Desktop application for downloading videos with yt-dlp"
arch=('x86_64')
url="https://github.com/milkyicedtea/mldy"
license=('Zlib')
depends=('gtk4' 'webkitgtk-6.0' 'hicolor-icon-theme' 'yt-dlp' 'ffmpeg')
makedepends=('go' 'bun' 'pkgconf')
optdepends=(
    'deno: JavaScript runtime for yt-dlp YouTube extraction'
    'nodejs: Alternative JavaScript runtime for yt-dlp'
    'bun: Alternative JavaScript runtime for yt-dlp'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('787b5ef1baedc5b6d99f696ac89038f30ea6e2bc53b57a52662ff1a02c5671e2')

prepare() {
    cd "$pkgname-$pkgver/frontend"
    bun install --frozen-lockfile
}

build() {
    cd "$pkgname-$pkgver"
    (cd frontend && bun run build)

    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

    # Mirrors the Wails production build flags (version drives the updater).
    CGO_ENABLED=1 GOOS=linux go build -tags production -buildvcs=false \
        -ldflags="-w -s -X main.version=$pkgver -linkmode=external -extldflags \"${LDFLAGS}\"" \
        -o mldy .
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 mldy "$pkgdir/usr/bin/mldy"
    install -Dm644 build/appicon.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/mldy.png"
    install -Dm644 packaging/linux/mldy.desktop "$pkgdir/usr/share/applications/mldy.desktop"
    install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# vim: set ft=sh:
