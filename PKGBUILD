# Maintainer: Yusuf Aktepe <yusuf@yusufaktepe.com>

pkgname=leaf-reader-bin
pkgver=0.22.4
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
sha256sums_x86_64=('cd2166e135421c6292e785adcebacd7bffceeaf80047b34c621a99be4e2b90c6')
sha256sums_aarch64=('b03d6d85fe41ede3732acbc49903ae0758f55414f5950134e0bc5bf87907e110')

package() {
    install -Dm755 "$srcdir/leaf" "$pkgdir/usr/bin/leaf"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/leaf-$pkgver.zsh" "$pkgdir/usr/share/zsh/site-functions/_leaf"
    install -Dm644 "$srcdir/leaf-$pkgver.fish" "$pkgdir/usr/share/fish/vendor_completions.d/leaf.fish"
}
