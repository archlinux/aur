# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=vim-denops
pkgver=8.0.2
pkgrel=1
pkgdesc='Vim ecosystem for writing plugins in Deno'
arch=(any)
groups=(vim-plugins)
url="https://github.com/vim-denops/denops.vim"
license=(MIT)
provides=(neovim-denops)
replaces=(neovim-denops)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('d99e7063378567e5d86a500b0bbe4325685825a8901e3fad4616122ad6674233')

PURGE_TARGETS=('usr/share/vim/vimfiles/doc/.gitignore')

package() {
    depends=(deno vim-plugin-runtime)
    cd "denops.vim-$pkgver"
    find autoload denops doc plugin \
        -type f -exec install -Dm644 '{}' "$pkgdir/usr/share/vim/vimfiles/{}" \;
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
