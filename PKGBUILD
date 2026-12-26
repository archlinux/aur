# Maintainer: Ilyas Turki <ilyasturki at gmail dot com>
pkgname=dircmp
pkgver=1.7.0
pkgrel=1
pkgdesc="Terminal TUI for comparing two directories side by side"
arch=('x86_64' 'aarch64')
url="https://github.com/ilyasturki/dircmp"
license=('MIT')
optdepends=('rclone: remote directory support')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('dircmp-bin')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e205e09b0c071bc32140af2b66255dc352cd51c46c15d745b1616affa411927f')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$pkgname-$pkgver"
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/dircmp "$pkgdir/usr/bin/dircmp"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    "$pkgdir/usr/bin/dircmp" completions bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/dircmp"
    "$pkgdir/usr/bin/dircmp" completions zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_dircmp"
    "$pkgdir/usr/bin/dircmp" completions fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/dircmp.fish"
}
