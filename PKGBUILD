pkgname=plasma-shortcuts-cheatsheet-git
_upstream=plasma-shortcuts-cheatsheet
_applet=org.kde.plasma.shortcutscheatsheet
pkgver=0.1.r6.g797a7d6
pkgrel=1
pkgdesc='Plasma 6 widget that lists configured global keyboard shortcuts'
arch=('any')
url='https://github.com/lubdhak7414/plasma6-shortcuts-cheatsheet'
license=('GPL-3.0-or-later')
depends=('plasma-workspace' 'plasma5support' 'kglobalacceld' 'systemd' 'kirigami' 'qt6-declarative')
makedepends=('git')
source=("${_upstream}::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_upstream"
    local version
    version=$(sed -nE 's/^[[:space:]]*"Version":[[:space:]]*"([^"]+)".*/\1/p' metadata.json)
    test -n "$version" || return 1
    printf '%s.r%s.g%s\n' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    cd "$srcdir/$_upstream"
    local appletdir="$pkgdir/usr/share/plasma/plasmoids/$_applet"
    install -Dm644 metadata.json "$appletdir/metadata.json"
    cp -R contents "$appletdir/"
}
