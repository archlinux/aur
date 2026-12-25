# Maintainer: Yusuf Aktepe <yusuf@yusufaktepe.com>

pkgname=leaf-reader-bin
pkgver=0.22.2
pkgrel=2
pkgdesc="Read PDFs, markdown files and web articles in the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/DeepanshuMishraa/leaf"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'alsa-lib')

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

sha256sums=('5ce570f8271245f040d38b305417f5e8ae0a11b86450526613af3df9024a7522'
            '07b372064cd548d6aabe95e13e27ed43de2d321b7414a4480b6e1760c33644c5')
sha256sums_x86_64=('f6ff383600738c81a0ec61c6308112eb2783f07c3a6fc0185f5d62c610c5692a')
sha256sums_aarch64=('8ff9ca3985bfc3a1de881c29a326f2fa3adc9ea76878d0064da1f1deb00fe167')

package() {
    install -Dm755 "$srcdir/leaf" "$pkgdir/usr/bin/leaf"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/leaf-$pkgver.zsh" "$pkgdir/usr/share/zsh/site-functions/_leaf"
    install -Dm644 "$srcdir/leaf-$pkgver.fish" "$pkgdir/usr/share/fish/vendor_completions.d/leaf.fish"
}
