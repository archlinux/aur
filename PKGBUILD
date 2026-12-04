# Maintainer: Andrea Fontana <andrea.fontana@example.com>
pkgname=hackerscad-git
_pkgname=hackerscad
pkgver=r590.94af079
pkgrel=1
pkgdesc="The hacker's CAD: parametric solid models written as code, edited with the mouse too"
arch=('x86_64')
url="https://hackerscad.com"
license=('GPL-3.0-only WITH LicenseRef-hackerscad-model-exception')
depends=('gtk4' 'libadwaita' 'gtksourceview5' 'opencascade' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
makedepends=('git' 'ldc' 'dub')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!debug')
source=("git+https://github.com/trikko/hackerscad.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname"
    # the D packages (dub.selections.json pins them) fetched here, kept in $srcdir
    export DUB_HOME="$srcdir/dub"
    dub describe >/dev/null
    dub describe :gui >/dev/null
}

build() {
    cd "$_pkgname"
    export DUB_HOME="$srcdir/dub"
    dub build -b release --compiler=ldc2 --skip-registry=all
    dub build -b release --compiler=ldc2 --skip-registry=all :gui
}

package() {
    cd "$_pkgname"
    install -Dm755 bin/hcad "$pkgdir/usr/bin/hcad"
    install -Dm755 bin/hackerscad "$pkgdir/usr/bin/hackerscad"
    install -d "$pkgdir/usr/share/hackerscad"
    cp -r data/icons data/language-specs "$pkgdir/usr/share/hackerscad/"
    install -Dm644 packaging/linux/it.andreafontana.hackerscad.gui.desktop \
        "$pkgdir/usr/share/applications/it.andreafontana.hackerscad.gui.desktop"
    install -Dm644 packaging/linux/hcad-mime.xml "$pkgdir/usr/share/mime/packages/hackerscad.xml"
    install -Dm644 data/logo/it.andreafontana.hackerscad.gui.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/it.andreafontana.hackerscad.gui.svg"
    install -Dm644 LICENSE MODEL-EXCEPTION.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}
