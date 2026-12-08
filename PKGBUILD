# Maintainer: Vendetta1871
pkgname=fcitx5-commit
pkgver=0.2.0
pkgrel=1
pkgdesc='fcitx5 addon that lets other programs insert text into the focused input field over D-Bus'
arch=('x86_64')
url='https://github.com/Vendetta1871/fcitx5-commit'
license=('GPL-3.0-or-later')
depends=('fcitx5' 'glibc' 'libgcc' 'libstdc++')
makedepends=('cmake')
conflicts=('fcitx5-commit-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4142c369fc0ffa4232af6ff18c672348bab824bf50f49e56a85605018ee2ae7e')

build() {
    cmake -B build -S "$pkgname-$pkgver" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build

    install -Dm644 "$pkgname-$pkgver/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
