# Maintainer: workonfire <kolucki62@gmail.com>

_pkgname=Stacks
pkgname=stacks-game-git
pkgver=1.0.0.r24.gaa561ab
pkgrel=3
pkgdesc="Color-and-number-matching card game for GNOME"
arch=('any')
url="https://github.com/workonfire/Stacks"
license=('GPL-3.0-or-later')
depends=(
    'gtk4'
    'hicolor-icon-theme'
    'libadwaita'
    'python'
    'python-gobject'
    'python-stackslib'
    'python-websockets'
)
makedepends=(
    'gettext'
    'git'
    'meson'
)
provides=('stacks-game')
conflicts=('stacks-game')
source=("${_pkgname}::git+${url}.git#branch=master")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_pkgname"
    if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
        git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
    else
        printf "1.0.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    fi
}

build() {
    arch-meson "$srcdir/$_pkgname" build
    meson compile -C build
}

package() {
    meson install -C build --destdir "$pkgdir"
    if [[ -f "$srcdir/$_pkgname/LICENSE" ]]; then
        install -Dm644 "$srcdir/$_pkgname/LICENSE" \
            "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
    fi
}
