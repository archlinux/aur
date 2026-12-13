# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=qsgreet-git
_pkgname=qsgreet
pkgver=r17.45437ae
pkgrel=1
pkgdesc="A greetd greeter built with Quickshell, running in Hyprland"
arch=(any)
url="https://github.com/dimgerasimou/qsgreet"
license=(GPL-3.0-or-later)
depends=(greetd hyprland qt6-declarative quickshell ttf-nerd-fonts-symbols)
optdepends=('qt6-multimedia: video backgrounds')
makedepends=(git qt6-shadertools)
options=(!debug)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=(etc/qsgreet/config.json etc/qsgreet/hyprland.lua)
source=("$_pkgname::git+$url.git")
sha256sums=(SKIP)

pkgver() {
    cd "$_pkgname"
    ( set -o pipefail
      git describe --long --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    )
}

build() {
    cd "$_pkgname"
    make
}

package() {
    cd "$_pkgname"
    make DESTDIR="$pkgdir" PREFIX=/usr install
}
