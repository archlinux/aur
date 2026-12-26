# Maintainer: Yusuf Aktepe <yusuf@yusufaktepe.com>

pkgname=leaf-reader-bin
pkgver=0.22.3
pkgrel=1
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

sha256sums=('91de1ed79d73200e366a08dc998e2ed22c65abe450b848a5a9ff92c5f37edeb7'
            '73b25bd47c8b825b0d91367ea56132b35f9e3bbdc6cb8e8dfd547e9d37e299a1')
sha256sums_x86_64=('e0ce5574f67fa1d4aa0fc7c4f86281a2472bc6c17ad0a36dffc0223776996155')
sha256sums_aarch64=('c8dac04cf7ef4eff05234dc9074498c91f87595a452e2200dff4dbbed0ff82ac')

package() {
    install -Dm755 "$srcdir/leaf" "$pkgdir/usr/bin/leaf"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/leaf-$pkgver.zsh" "$pkgdir/usr/share/zsh/site-functions/_leaf"
    install -Dm644 "$srcdir/leaf-$pkgver.fish" "$pkgdir/usr/share/fish/vendor_completions.d/leaf.fish"
}
