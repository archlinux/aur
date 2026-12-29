# Maintainer: adrianpriza-ai <coreygit1@gmail.com>

pkgname=alps-pm
pkgver=1.2.2
pkgrel=1
pkgdesc="A unified frontend for Linux package managers (Advanced Linux Package System)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/adrianpriza-ai/alps"
license=('MIT')
depends=('pacman')
makedepends=('go')
provides=('alps')
conflicts=('alps')
optdepends=(
    'git: required for AUR makepkg fallback'
    'base-devel: required for AUR makepkg fallback'
    'yay: preferred AUR helper'
    'coreutils: alps-more entries (mkdir, cp, chmod, gzip, ln)'
    'tar: alps-more entries using .tar.gz/.tar.xz/.tar.bz2 archives'
    'unzip: alps-more entries using .zip archives'
    'bash: running alps-more entry scripts'
    'fakeroot: alps-more entries requiring fakeroot'
    'jq: alps-more installed package completion'
    'systemd: alps-more entries managing systemd services'
    'shadow: alps-more entries using useradd/userdel'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('ab23ea4cc7ec72bec4708b23971846e1d517add875c926b7a8eaebcb834277c6')

prepare() {
    cd "alps-$pkgver"
    export GOPATH="$srcdir/gopath"
    go mod download
}

build() {
    cd "alps-$pkgver"
    export CGO_ENABLED=0
    export GOPATH="$srcdir/gopath"
    go build -trimpath -ldflags="-s -w -X main.Version=v$pkgver" -o alps .
}

check() {
    cd "alps-$pkgver"
    export GOPATH="$srcdir/gopath"
    go test ./...
}

generate_completions() {
    local src="$1" dest="$2"
    local tmp shell

    tmp=$(mktemp -d) || return 0
    cp "$src" "$tmp/alps-pm"
    chmod +x "$tmp/alps-pm"
    ln -s alps-pm "$tmp/alps"

    for shell in bash fish zsh; do
        if ! "$tmp/alps" completion "$shell" > "$tmp/alps.$shell" 2>/dev/null; then
            warning "Could not generate $shell completions"
            continue
        fi
        case "$shell" in
            bash)
                sed 's/^complete -F _alps_completions alps$/complete -F _alps_completions alps alps-pm/' \
                    "$tmp/alps.bash" > "$tmp/alps.bash.pm"
                install -Dm644 "$tmp/alps.bash.pm" "$dest/usr/share/bash-completion/completions/alps"
                ln -sf alps "$dest/usr/share/bash-completion/completions/alps-pm"
                ;;
            fish)
                install -Dm644 "$tmp/alps.fish" "$dest/usr/share/fish/vendor_completions.d/alps.fish"
                sed 's/-c alps /-c alps-pm /g' "$tmp/alps.fish" \
                    > "$dest/usr/share/fish/vendor_completions.d/alps-pm.fish"
                ;;
            zsh)
                sed '1s/^#compdef alps$/#compdef alps alps-pm/' "$tmp/alps.zsh" \
                    > "$tmp/_alps"
                install -Dm644 "$tmp/_alps" "$dest/usr/share/zsh/site-functions/_alps"
                ;;
        esac
    done

    rm -rf "$tmp"
}

package() {
    cd "alps-$pkgver"

    install -Dm755 alps "$pkgdir/usr/bin/alps-pm"
    ln -sf alps-pm "$pkgdir/usr/bin/alps"

    generate_completions "alps" "$pkgdir"

    install -Dm644 LICENSE \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    install -Dm644 README.md \
        "$pkgdir/usr/share/doc/$pkgname/README.md"
}
