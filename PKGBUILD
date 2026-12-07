# Maintainer: Bun Bun <bun.bun@tuta.io>

pkgname=asciigears-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='glxgears running in your terminal'
arch=('x86_64')
url='https://git.bun.root.sx/bun/asciigears'
license=('MIT')
depends=('gcc-libs' 'glibc')
provides=('asciigears')
conflicts=('asciigears')
source=("${pkgname%-bin}-$pkgver::$url/releases/download/$pkgver/asciigears-glibc.x86_64"
        "LICENSE-$pkgver::$url/raw/tag/$pkgver/LICENSE")
sha256sums=('SKIP'
            'SKIP')

package() {
    install -Dm755 "$srcdir/${pkgname%-bin}-$pkgver" "$pkgdir/usr/bin/${pkgname%-bin}"
    install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
