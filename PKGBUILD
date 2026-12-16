# Maintainer: Yusuf Aktepe <yusuf@yusufaktepe.com>

pkgname=leaf-reader-bin
pkgver=0.22.0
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

sha256sums=('d38a97095da8547cb1ae8b6b6efb34308237ff9637e32a81b8037c06c242ac7b'
            'f28b8226f719c9a17abea44f3d8cf0cb2693ea43873d5fc52c09f31c09e1cba4')
sha256sums_x86_64=('8533cfc4a32d9fcacc8719cdd869f365956e49d212781c1c051a013f92a5bc50')
sha256sums_aarch64=('8529d6bba9b9c1f484117c4fda00ffa865a02034cc8a8c2291b4a4f6e4415b99')

package() {
    install -Dm755 "$srcdir/leaf" "$pkgdir/usr/bin/leaf"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/leaf-$pkgver.zsh" "$pkgdir/usr/share/zsh/site-functions/_leaf"
    install -Dm644 "$srcdir/leaf-$pkgver.fish" "$pkgdir/usr/share/fish/vendor_completions.d/leaf.fish"
}
