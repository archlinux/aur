# Maintainer: LIghtJUNction <https://github.com/LIghtJUNction>
pkgname=oh-my-ztty-git
pkgver=r169.gef3ef7edbbee
pkgrel=1
epoch=1
pkgdesc='Rolling Project Z terminal workspace with shell presets and tool integration'
arch=('any')
url='https://github.com/LIghtJUNction/oh-my-ztty'
license=('MIT')
depends=('coreutils' 'diffutils' 'findutils' 'grep' 'util-linux' 'zsh' 'ztty' 'git' 'openssh')
makedepends=('python')
optdepends=('python: dotfile generation and completion management'
            'zrun: native default shell'
            'ssmcp: on-demand MCP connections'
            'zfetch: system information'
            'neovim: Ink editor profile'
            'ripgrep: editor file and text search'
            'fzf: fuzzy finder profile'
            'bat: source preview profile'
            'tmux: multiplexer profile')
provides=('oh-my-ztty')
conflicts=('oh-my-ztty' 'oh-my-ztty-bin')
source=("oh-my-ztty::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/oh-my-ztty"
    printf 'r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=12 HEAD)"
}

check() {
    cd "$srcdir/oh-my-ztty"
    sh -n install.sh
    sh -n uninstall.sh
    sh -n bin/omztty
    zsh -n config/zsh/.zshrc
}

package() {
    cd "$srcdir/oh-my-ztty"
    local runtime="$pkgdir/usr/share/oh-my-ztty"
    python scripts/build_bundle.py --arch any --rolling --stage "$pkgdir/usr"
    printf 'pacman\n%s\n' "$pkgname" > "$runtime/PACKAGE_MANAGER"
    install -Dm644 packaging/oh-my-ztty.desktop "$pkgdir/usr/share/applications/oh-my-ztty.desktop"
    install -Dm644 packaging/oh-my-ztty.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/oh-my-ztty.svg"
    install -Dm644 packaging/omztty.1 "$pkgdir/usr/share/man/man1/omztty.1"
    install -d "$pkgdir/usr/share/zsh/site-functions"
    ln -s ../../oh-my-ztty/packaging/completions/_omztty "$pkgdir/usr/share/zsh/site-functions/_omztty"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
