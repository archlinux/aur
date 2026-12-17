# Maintainer: Jérôme Poulin <jeromepoulin@gmail.com>
pkgname=claude-conversation-search-bin
_pkgname=claude-conversation-search
pkgver=2.1.0
pkgrel=1
pkgdesc="CLI + MCP tool for searching Claude Code conversation history with Tantivy/BM25"
arch=('x86_64' 'aarch64')
url="https://github.com/ticpu/claude-conversation-search-mcp"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
validpgpkeys=('E5998E49DC9E1DCFDB9B46EC77EBA10790CFFCCD')
source=("$_pkgname-$pkgver.tar.xz::$url/releases/download/v$pkgver/$_pkgname-$pkgver.tar.xz"
        "$_pkgname-$pkgver.tar.xz.asc::$url/releases/download/v$pkgver/$_pkgname-$pkgver.tar.xz.asc")
source_x86_64=("$_pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/$_pkgname-linux-x86_64"
               "$_pkgname-$pkgver-x86_64.asc::$url/releases/download/v$pkgver/$_pkgname-linux-x86_64.asc")
source_aarch64=("$_pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/$_pkgname-linux-aarch64"
                "$_pkgname-$pkgver-aarch64.asc::$url/releases/download/v$pkgver/$_pkgname-linux-aarch64.asc")
sha256sums=('89d1f4eb8e034664c9148bbaafbdd6d0b01c19fb04743a881f7427aaddf6c00e'
            'SKIP')
sha256sums_x86_64=('8f043722c732380f566d4433e431addcf94dd20f204eac12947a9533f7a617d8'
                   'SKIP')
sha256sums_aarch64=('1d91ef0729522a5faaac8e1e4256f78b44022ddafd7378dd8e4b18e292b1fb53'
                    'SKIP')

package() {
    local bin="$pkgdir/usr/bin/$_pkgname"
    install -Dm755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$bin"
    install -dm755 "$pkgdir/usr/share/bash-completion/completions" \
        "$pkgdir/usr/share/zsh/site-functions" \
        "$pkgdir/usr/share/fish/vendor_completions.d"
    "$bin" completions bash > "$pkgdir/usr/share/bash-completion/completions/$_pkgname"
    "$bin" completions zsh > "$pkgdir/usr/share/zsh/site-functions/_$_pkgname"
    "$bin" completions fish > "$pkgdir/usr/share/fish/vendor_completions.d/$_pkgname.fish"
    cd "$_pkgname-$pkgver"
    install -Dm644 packaging/$_pkgname-index.service "$pkgdir/usr/lib/systemd/user/$_pkgname-index.service"
    install -Dm644 packaging/$_pkgname-index.socket "$pkgdir/usr/lib/systemd/user/$_pkgname-index.socket"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
