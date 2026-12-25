# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=zotp
pkgver=0.3.0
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
b2sums=('7f5d3d93ea94d8b518d9e705fc5fd92545a7098cc3c29d6dfce482118c3f1e25b1e1428172a76e1c52d57694e96bf1a98fe2339e60f93a91ca170476b128a13b')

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
