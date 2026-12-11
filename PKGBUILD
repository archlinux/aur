# Maintainer: workonfire <kolucki62@gmail.com>

_pkgname=Stacks
pkgname=stacks-game-git
pkgver=1.0.0.r24.gaa561ab
pkgrel=2
pkgdesc="An UNO-style card game client built for the GNOME desktop"
arch=('any')
url="https://github.com/workonfire/Stacks"
license=('MIT')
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
    'python-build'
    'python-hatchling'
    'python-installer'
    'python-wheel'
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
    cd "$srcdir/$_pkgname"
    for po in po/*/LC_MESSAGES/stacks.po; do
        [[ -f "$po" ]] && msgfmt -o "${po%.po}.mo" "$po"
    done
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$_pkgname"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 packaging/eu.wzium.Stacks.desktop \
        "$pkgdir/usr/share/applications/eu.wzium.Stacks.desktop"
    install -Dm644 src/stacks/assets/icons/hicolor/scalable/apps/eu.wzium.Stacks.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/eu.wzium.Stacks.svg"
    for mo in po/*/LC_MESSAGES/stacks.mo; do
        [[ -f "$mo" ]] || continue
        local lang="${mo#po/}"
        lang="${lang%%/LC_MESSAGES/*}"
        install -Dm644 "$mo" "$pkgdir/usr/share/locale/${lang}/LC_MESSAGES/stacks.mo"
    done
    if [[ -f LICENSE ]]; then
        install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
    fi
}
