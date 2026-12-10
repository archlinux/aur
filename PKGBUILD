# Maintainer: Ivan Potiienko (xxanqw)
pkgname=gtasa-open-downgrader-git
pkgver=0.3.3.r114.g0956208
pkgrel=1
pkgdesc='Downgrade GTA San Andreas and manage mods and multiplayer clients (development version)'
arch=('x86_64')
url='https://github.com/xxanqw/gtasa-open-downgrader'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxinerama' 'libxkbcommon' 'libxrandr' 'libxxf86vm' 'wayland' 'xz')
makedepends=('git' 'go' 'mingw-w64-gcc' 'python')
provides=('gtasa-open-downgrader')
conflicts=('gtasa-open-downgrader')
options=('!strip' '!debug')
source=("gtasa-open-downgrader::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/gtasa-open-downgrader"
    local version=${pkgver%%.r*} tag
    if tag=$(git describe --tags --abbrev=0 --match 'v[0-9]*' --exclude 'v*-*' 2>/dev/null) &&
        [[ "$tag" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ &&
           $(printf '%s\n' "$version" "${tag#v}" | LC_ALL=C sort -V | tail -n 1) == "${tag#v}" ]]; then
        version=${tag#v}
    fi
    # Keep revisions increasing when a stable tag matches the development base.
    printf '%s.r%s.g%s\n' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$srcdir/gtasa-open-downgrader"
    GOTOOLCHAIN=local go mod download
}

build() {
    cd "$srcdir/gtasa-open-downgrader"
    export GOTOOLCHAIN=local
    VERSION="v${pkgver%%.r*}-dev+${pkgver#*.r}" bash scripts/build.sh online
    CC=x86_64-w64-mingw32-gcc WINDRES=x86_64-w64-mingw32-windres bash scripts/build-launcher.sh
}

package() {
    cd "$srcdir/gtasa-open-downgrader"
    bash packaging/arch/install-package.sh "$pkgdir" "$pkgname"
}
