# Maintainer: rozeraf <136557397+rozeraf@users.noreply.github.com>

pkgname=elx-bin
_name=elx
pkgver=0.4.0
pkgrel=1
pkgdesc='Fast, configurable ls replacement with git status, tree view and gitignore-aware filtering (prebuilt binary)'
arch=('x86_64')
url='https://github.com/rozeraf/elx'
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('ttf-nerd-fonts-symbols: file icons')
provides=("$_name=$pkgver")
conflicts=("$_name")
# The release binary is already stripped and has no debug info.
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
# The release publishes this checksum as the .b2 asset next to the tarball.
b2sums=('2b46b604b93a3d46013c891d22d058c4dbdbdecd484a55c16946c738500bf4a00ab4d8198ba4a708664fd62af117d9b6c2788ede6f1477d49b78807b71ca6063')

package() {
    cd "$_name-$pkgver-x86_64-unknown-linux-gnu"
    install -Dm755 elx "$pkgdir/usr/bin/elx"
    install -Dm644 elx.1 "$pkgdir/usr/share/man/man1/elx.1"
    install -Dm644 completions/elx.bash "$pkgdir/usr/share/bash-completion/completions/elx"
    install -Dm644 completions/_elx "$pkgdir/usr/share/zsh/site-functions/_elx"
    install -Dm644 completions/elx.fish "$pkgdir/usr/share/fish/vendor_completions.d/elx.fish"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE THIRD-PARTY-LICENSES.html
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md SPEC.md
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/docs/" docs/config.md docs/screenshot.png
}
