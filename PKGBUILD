# Maintainer: Rizki Rakasiwi <rizkirr.xyz@gmail.com>
pkgname=muslimtify
pkgver=0.5.1
pkgrel=1
pkgdesc="An Islamic prayer time notification daemon for Linux, with a command line tool and a desktop app"
arch=('x86_64' 'aarch64')
url="https://www.muslimtify.org"
license=('GPL-3.0-only')
# raylib's GLFW loads the X11 libraries at run time, so they are not picked up from the binary.
depends=('libnotify' 'curl' 'libglvnd' 'glu' 'libx11' 'libxrandr' 'libxinerama' 'libxcursor'
         'libxi')
makedepends=('cmake' 'pkgconf' 'libnotify' 'curl' 'libx11' 'libxrandr' 'libxinerama'
             'libxcursor' 'libxi' 'mesa' 'glu')
install=muslimtify.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/muslimtify-org/muslimtify/archive/v$pkgver.tar.gz")
sha256sums=('7a90d323ccabc80f7a869fdf47d1a654a4bf136d4b9f9bc9c1713a65ea0cfc2a')

build() {
    cmake -B build -S "$pkgname-$pkgver" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build

    # Ship a user preset so the service auto-enables for each user.
    install -Dm644 /dev/stdin \
        "$pkgdir/usr/lib/systemd/user-preset/90-muslimtify.preset" <<<'enable muslimtify.service'
}
