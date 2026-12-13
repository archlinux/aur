# Maintainer: DreamMaoMao <maoopzopaasnmakslpo@gmail.com>

pkgname=wayshowkey-git
_pkgname=wayshowkey
pkgver=0.1.1.r2.gd94fda4
pkgrel=1
pkgdesc='Displays keys and mouse event in wayland desktop'
arch=('x86_64' 'armv7h' 'aarch64')
url='https://github.com/DreamMaoMao/wayshowkey'
license=('GPL')
depends=('cairo' 'pango' 'libinput' 'libxkbcommon' 'wayland' 'systemd-libs')
makedepends=('git' 'meson' 'wayland-protocols')
provides=('wayshowkey')
conflicts=('wayshowkey')
source=("$_pkgname::git+https://github.com/DreamMaoMao/wayshowkey")
sha512sums=('SKIP')

pkgver() {
    cd "$srcdir/$_pkgname"

    ( set -o pipefail
      git describe --long --tags --abbrev=7 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    )
}

build() {
    mkdir build
    arch-meson build $_pkgname
    ninja -C build
}

package() {
    DESTDIR="$pkgdir" ninja -C build install

    if [[ ! -x "$pkgdir/usr/bin/wayshowkey" ]]; then
        error "wayshowkey was not installed; update the upstream repository first"
    fi

    chmod u+s "$pkgdir/usr/bin/wayshowkey"
}
