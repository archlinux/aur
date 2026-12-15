# Maintainer: gkhanC <https://github.com/gkhanC>
pkgname=day-git
pkgver=0.1.0.r1.g0000000
pkgrel=1
pkgdesc="Zsh & Bash compatible zero-dependency smart daily/weekly schedule manager"
arch=('any')
url="https://github.com/gkhanC/day"
license=('MIT')
depends=('awk')
makedepends=('git')
optdepends=(
    'zsh: Zsh completion and RPROMPT integration'
    'bash: Bash completion'
    'git: Automatic schedule sync'
)
provides=('day')
conflicts=('day')
source=("day::git+https://github.com/gkhanC/day.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/day"
    printf "0.1.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

check() {
    cd "$srcdir/day"
    sh tests/run_tests.sh
}

package() {
    cd "$srcdir/day"
    make DESTDIR="$pkgdir" PREFIX=/usr install
}

