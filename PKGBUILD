# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=neovim-render-markdown-git
_pkgname="${pkgname%-git}"
pkgver=8.15.0.r3.g980585a
pkgrel=1
pkgdesc="Improve viewing Markdown in Neovim"
arch=(any)
url="https://github.com/MeanderingProgrammer/render-markdown.nvim"
license=(MIT)
groups=(neovim-plugins)
makedepends=(git openssh)
# checkdepends=(just neovim-plenary neovim-nvim-treesitter)
provides=("$_pkgname")
conflicts=("$_pkgname")
changelog=
source=("$_pkgname::git+$url"
        MeanderingProgrammer.keys)
sha256sums=('SKIP'
            '39608ca8d2fd74b1b9993f0c803e5bc70002784468ef0d93791187a0963233fd')

pkgver() {
    git -C "$_pkgname" describe --long --tags | sed 's/^v//;s/-/.r/;s/-/./;'
}

prepare() {
    git -C "$_pkgname" -c gpg.ssh.allowedSignersFile="$srcdir/MeanderingProgrammer.keys" verify-tag "v$pkgver"
}

# check() {
#     cd "$pkgname"
#     just test
# }

package() {
    depends=(neovim)
    local dirs=(doc lua plugin)

    cd "$_pkgname"
    find "${dirs[@]}" -type f -exec install -Dm644 '{}' "$pkgdir/usr/share/nvim/site/dist/start/$_pkgname/{}" \;
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
