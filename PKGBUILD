# Maintainer: Remik1r3n <remik1r3n@outlook.com>
# Contributor: Timothy Gu <timothygu99@gmail.com>
# Contributor: Ivan Shapovalov <intelfx@intelfx.name>

## links
# https://gitlab.freedesktop.org/libfprint/libfprint
# https://github.com/Remik1r3n/libfprint-remicrfp

_pkgname=libfprint
pkgname=libfprint-remicrfp-git
pkgver=1.94.100.r2079.g51cb543
pkgrel=1
pkgdesc='Library for fingerprint readers (upstream master with standalone remicrfp ChromeOS EC MoC driver)'
url='https://github.com/Remik1r3n/libfprint-remicrfp'
license=('LGPL-2.1-or-later')
arch=('x86_64')

depends=(
    'libgudev'
    'libgusb'
    'nss'
    'pixman'
)
makedepends=(
    'git'
    'glib2-devel'
    'gobject-introspection'
    'gtk-doc'
    'meson'
)
checkdepends=(
    'python'
    'python-cairo'
    'python-gobject'
    'umockdev'
)

provides=(
    "$_pkgname=$pkgver"
    'libfprint-2.so'
)
conflicts=("$_pkgname")

_pkgsrc='libfprint-remicrfp'
source=("$_pkgsrc::git+https://github.com/Remik1r3n/libfprint-remicrfp.git#branch=remicrfp")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_pkgsrc" || return 1

    local version revision commit
    version=$(sed -nE "s/^[[:space:]]*version:[[:space:]]*'([^']+)'.*/\1/p" meson.build) || return 1
    if [[ -z $version ]]; then
        printf '%s\n' 'Could not find the project version in meson.build' >&2
        return 1
    fi
    revision=$(git rev-list --count HEAD) || return 1
    commit=$(git rev-parse --short=7 HEAD) || return 1
    printf '%s.r%s.g%s\n' "$version" "$revision" "$commit"
}

build() {
    local _meson_opts=(
        -Ddrivers=all
        -Dinstalled-tests=false
    )

    arch-meson "$_pkgsrc" build "${_meson_opts[@]}"
    meson compile -C build
}

check() {
    meson test -C build --print-errorlogs
}

package() {
    DESTDIR="$pkgdir" meson install -C build
}
