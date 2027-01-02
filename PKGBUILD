# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=neovim-render-markdown
pkgver=8.15.0
pkgrel=1
pkgdesc="Improve viewing Markdown in Neovim"
arch=(any)
url="https://github.com/MeanderingProgrammer/render-markdown.nvim"
license=(MIT)
groups=(neovim-plugins)
makedepends=(git openssh)
# checkdepends=(just neovim-plenary neovim-nvim-treesitter)
changelog=
source=("$pkgname::git+$url#tag=v$pkgver"
        MeanderingProgrammer.keys)
sha256sums=('40d4a46a352d40efdd5c314042623710df54921ce41c98250a566f96b0d48a1e'
            '39608ca8d2fd74b1b9993f0c803e5bc70002784468ef0d93791187a0963233fd')

prepare() {
    git -C "$pkgname" -c gpg.ssh.allowedSignersFile="$srcdir/MeanderingProgrammer.keys" verify-tag "v$pkgver"
}

# check() {
#     cd "$pkgname"
#     just test
# }

package() {
    depends=(neovim)
    local dirs=(doc lua plugin)

    cd "$pkgname"
    find "${dirs[@]}" -type f -exec install -Dm644 '{}' "$pkgdir/usr/share/nvim/site/dist/start/$pkgname/{}" \;
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
