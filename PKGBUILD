# Maintainer: Prabhat Kumar <hi@prbhtkumr.xyz>
pkgname=gaur
pkgver=1.3.1
pkgrel=1
pkgdesc="A beautiful, interactive TUI for Arch Linux package management"
arch=('x86_64' 'aarch64')
url="https://github.com/prbhtkumr/gaur"
license=('GPL-3.0-only')
depends=('fzf' 'pacman-contrib' 'glibc')
makedepends=('go>=1.26')
optdepends=(
    'paru: AUR helper (recommended)'
    'yay: AUR helper (alternative)'
    'reflector: mirror list updates'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/prbhtkumr/gaur/archive/v$pkgver.tar.gz")
sha256sums=('03ff5a083c8ee80953e0c605c7231d5b2e69d2fdc467892b96ac7e35b8e1569c')

prepare() {
    cd "$pkgname-$pkgver"
    go mod download
}

build() {
    cd "$pkgname-$pkgver"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    
    go build -v -ldflags "-linkmode=external -extldflags \"${LDFLAGS}\" -X main.Version=$pkgver" -o "$pkgname" .
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
