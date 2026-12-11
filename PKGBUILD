# Maintainer: LEV7n <levinez.michael@gmail.com>
pkgname=arena.ai
pkgver=1.0.0
pkgrel=1
pkgdesc="Unofficial lightweight standalone desktop client for arena.ai (WebKitGTK, zero Electron)"
arch=('x86_64' 'aarch64')
url="https://arena.ai"
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1')
makedepends=('pkgconf' 'gcc')
source=(
    'arena.c'
    'arena.ai.desktop'
    'arena.ai.svg::https://arena.ai/images/favicon-rebrand.svg'
)
sha256sums=('8f86ad08b18fbe8670be992eb95a0a87cf5789a8dcfcbaabac6959d60e163802'
            '6100d692862db786d66a940a38deef2d11f831858e3d592f663fb717a93b9ec1'
            'e5ab96c72117b4605ae7f24e0d72f4a3c3bd70c86dac5b5ee94b14edf9331854')

build() {
    cd "$srcdir"
    gcc -O2 $CFLAGS arena.c $(pkgconf --cflags --libs gtk+-3.0 webkit2gtk-4.1) $LDFLAGS -o arena.ai
}

package() {
    # 1. Бинарник
    install -Dm755 "$srcdir/arena.ai" "$pkgdir/usr/bin/arena.ai"

    # 2. Desktop-файл
    install -Dm644 "$srcdir/arena.ai.desktop" "$pkgdir/usr/share/applications/arena.ai.desktop"

    # 3. Иконка
    install -Dm644 "$srcdir/arena.ai.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/arena.ai.svg"

    # 4. Симлинк на иконку в pixmaps
    install -d "$pkgdir/usr/share/pixmaps"
    ln -s /usr/share/icons/hicolor/scalable/apps/arena.ai.svg "$pkgdir/usr/share/pixmaps/arena.ai.svg"
}
