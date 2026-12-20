# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=zotp
pkgver=0.1.0
pkgrel=1
pkgdesc='Zero-dependency RFC 6238 TOTP authenticator CLI written in Zig'
arch=('x86_64' 'aarch64')
url='https://github.com/crabvk/zotp'
license=('MIT')
depends=()
makedepends=('zig>=0.17.1')
optdepends=(
    'wl-clipboard: copy TOTP codes to clipboard on Wayland'
    'xclip: copy TOTP codes to clipboard on X11'
    'xsel: copy TOTP codes to clipboard on X11'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
b2sums=('a6df39101cb20b0342a535a49cde9556e90f0ed6416523ef0737f7b57272614c7006ff93f9fb78afadce44e1cd3aff6d64175f8b948e2d60d280ae185cf7cf91')

build() {
    cd "$pkgname-$pkgver"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
    DESTDIR="build" zig build \
        --summary all \
        --prefix /usr \
        --release=small \
        --build-id=sha1 \
        -Dcpu=baseline
}

check() {
    cd "$pkgname-$pkgver"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
    zig build test \
        --summary all \
        -Dcpu=baseline
}

package() {
    cd "$pkgname-$pkgver"
    cp -a build/* "$pkgdir"
    install -Dm644 completions/zotp.bash "$pkgdir/usr/share/bash-completion/completions/zotp"
    install -Dm644 completions/zotp.fish "$pkgdir/usr/share/fish/vendor_completions.d/zotp.fish"
    install -Dm644 completions/_zotp "$pkgdir/usr/share/zsh/site-functions/_zotp"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
