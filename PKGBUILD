# Maintainer: flouda <tnd@flouda.io>
pkgname=lull
pkgver=1.3
pkgrel=1
pkgdesc="A calm markdown editor with vim keys"
arch=('any')
url="https://git.flouda.net/arch/lull"
license=('GPL-3.0-or-later')
depends=(
    'python'
    'python-gobject'
    'gtk4'
    'libadwaita'
    'gtksourceview5'
    'gdk-pixbuf2'
    'tree-sitter'
    'tree-sitter-markdown'
    'hicolor-icon-theme'    # the icon folders the logo goes into
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('347872c2b3eeaf35946f825c8f5a26d2a7b04ce81021aba20c74d7eb2b204873')

package() {
    cd "$srcdir/$pkgname"

    # The same layout as the repository, so that Lull finds its own files. :help shows
    # the README.
    local app="$pkgdir/usr/share/lull"
    install -Dm755 bin/lull "$app/bin/lull"
    install -Dm644 -t "$app/lull" lull/*.py
    install -Dm644 README.md "$app/README.md"

    # Lull may not write there, so compile it now, or every start would do that again.
    python -m compileall -q --invalidation-mode checked-hash \
        -s "$pkgdir" -p / "$app/lull"

    install -d "$pkgdir/usr/bin"
    ln -s ../share/lull/bin/lull "$pkgdir/usr/bin/lull"

    install -Dm644 -t "$pkgdir/usr/share/applications" data/net.flouda.Lull.desktop
    install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" data/net.flouda.Lull.svg
}
