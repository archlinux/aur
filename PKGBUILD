pkgname=bonsai
pkgver=2.3.1
pkgrel=1
pkgdesc="Terminal-based disk usage analyzer, TUI remake of GNOME Baobab"
arch=('x86_64')
url="https://github.com/orrnithogalum/bonsai"
license=('AGPL-3.0-or-later')
depends=('glibc' 'gcc-libs')
makedepends=('cmake' 'gcc' 'git' 'xxd')
source=("git+$url.git#tag=v$pkgver")
md5sums=('b3bd0cea058338bf26ae6316fc9369e5')

build() {
        cd "$pkgname"

        cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
        cmake --build build
}

package() {
        cd "$pkgname"
        install -Dm755 build/bonsai "$pkgdir/usr/bin/bonsai"
        install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
        install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
