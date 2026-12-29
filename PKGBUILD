# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=qsgreet-git
_pkgname=qsgreet
pkgver=r32.17f41a2
pkgrel=1
pkgdesc="A login screen for greetd and a lock screen, built with Quickshell"
arch=(any)
url="https://github.com/dimgerasimou/qsgreet"
license=(GPL-3.0-or-later)
depends=(greetd hyprland qt6-declarative quickshell ttf-nerd-fonts-symbols)
optdepends=('qt6-multimedia: video backgrounds'
            'grim: blurred desktop behind the lock screen'
            'hem: change the settings in a window')
makedepends=(git qt6-shadertools)
options=(!debug)
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=(etc/qsgreet/greeter.toml etc/qsgreet/hyprland.lua)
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
