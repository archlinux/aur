# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=vim-fern
pkgver=1.59.4
pkgrel=1
pkgdesc="General purpose asynchronous tree viewer"
arch=(any)
url="https://github.com/lambdalisue/fern.vim"
license=(MIT)
groups=(vim-plugins)
optdepends=(
    'gomi: trash-bin functionality'
    'trash-cli: trash-bin functionality'
)
checkdepends=(vim-themis)
provides=(neovim-fern)
replaces=(neovim-fern)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('96df873d98d7c23f1b2736efbe43c53384e9e1ae42e791e0c1f99d3f682c73dc')

check() {
    cd "$pkgname-$pkgver"
    themis test
}

package() {
    depends=(vim-plugin-runtime)
    cd "$pkgname-$pkgver"
    find autoload doc ftplugin plugin syntax \
        -type f -exec install -Dvm644 '{}' "$pkgdir/usr/share/vim/vimfiles/{}" \;
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
