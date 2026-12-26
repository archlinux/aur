# Maintainer: Ilyas Turki <ilyasturki at gmail dot com>
pkgname=dircmp-bin
pkgver=1.8.1
pkgrel=1
pkgdesc="Terminal TUI for comparing two directories side by side"
arch=('x86_64' 'aarch64')
url="https://github.com/ilyasturki/dircmp"
license=('MIT')
optdepends=('rclone: remote directory support')
provides=('dircmp')
conflicts=('dircmp')
options=('!strip' '!debug')
source=("LICENSE-$pkgver::$url/raw/v$pkgver/LICENSE")
source_x86_64=("$pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/dircmp-linux-x64")
source_aarch64=("$pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/dircmp-linux-arm64")
sha256sums=('81f3b090c320900c3dc25b0a58d2d406ead29aa63487fb8c591994da1ae6b894')
sha256sums_x86_64=('816f80d1e0208eda69c9015af96f8e7ad8dea7d84e8d5a980c3d117121538bbc')
sha256sums_aarch64=('1db0021005357bd2afde5a35ed9fe22769f1b9c7ebacec2f95e2fb70e7b98435')

package() {
    install -Dm755 "$pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/dircmp"
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    "$pkgdir/usr/bin/dircmp" completions bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/dircmp"
    "$pkgdir/usr/bin/dircmp" completions zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_dircmp"
    "$pkgdir/usr/bin/dircmp" completions fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/dircmp.fish"
}
