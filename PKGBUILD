# Maintainer: shorin <2433516202@qq.com>
pkgname=thunar-smart-actions-git
pkgver=r12.ef9b9d3
pkgrel=1
pkgdesc="Thunar plugin that adds your own scripts to the context menu and only shows them when they are useful"
arch=('x86_64' 'aarch64')
url="https://github.com/SHORiN-KiWATA/thunar-smart-actions"
license=('GPL-3.0-or-later')

depends=('thunar' 'gtk3' 'glib2' 'glibc')
makedepends=('git')
provides=('thunar-smart-actions')
conflicts=('thunar-smart-actions')
options=('!debug')

source=("git+https://github.com/SHORiN-KiWATA/thunar-smart-actions.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/thunar-smart-actions"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    make -C "$srcdir/thunar-smart-actions"
}

package() {
    cd "$srcdir/thunar-smart-actions"
    make DESTDIR="$pkgdir" install
    install -Dm644 README.md "$pkgdir/usr/share/doc/thunar-smart-actions/README.md"
}
