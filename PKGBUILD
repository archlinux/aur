# Maintainer: Yusuf Aktepe <yusuf@yusufaktepe.com>

pkgname=leaf-reader-bin
pkgver=0.21.2
pkgrel=1
pkgdesc="Read PDFs, markdown files and web articles in the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/DeepanshuMishraa/leaf"
license=('MIT')
depends=('glibc' 'gcc-libs' 'alsa-lib')

_url_raw="https://raw.githubusercontent.com/DeepanshuMishraa/leaf/v$pkgver"

source=(
    "leaf-$pkgver.zsh::$_url_raw/completions/_leaf"
    "leaf-$pkgver.fish::$_url_raw/completions/leaf.fish"
)

source_x86_64=(
    "$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/leaf-x86_64-unknown-linux-gnu.tar.gz"
)

source_aarch64=(
    "$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/leaf-aarch64-unknown-linux-gnu.tar.gz"
)

sha256sums=('2cbfbe3c6f010391baa98e70d53976f4d39925b3f9f1ea7a91171d2a405cc388'
            'f5d09af7ec34efe73a73fd01dad1eede398169a10055f516e352bea83f44e2d9')
sha256sums_x86_64=('9d1a133c61a4bb69b4837db5ed22e2c717c4cdac8ed687b4ee16f538cefb57a7')
sha256sums_aarch64=('a21abb56c8f8228def52e081a3d2d541e3014d695f657d15c32aa5d62f5b5d73')

package() {
    install -Dm755 "$srcdir/leaf" "$pkgdir/usr/bin/leaf"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/leaf-$pkgver.zsh" "$pkgdir/usr/share/zsh/site-functions/_leaf"
    install -Dm644 "$srcdir/leaf-$pkgver.fish" "$pkgdir/usr/share/fish/vendor_completions.d/leaf.fish"
}
