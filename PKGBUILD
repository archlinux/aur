# Maintainer: Shisones <shisones745@proton.me>

pkgname=waka-bin
pkgver=0.1.8
pkgrel=1
pkgdesc="A front-end for libalpm, inspired by nala (prebuilt binary)"
url="https://github.com/Shisones/Waka"
license=('GPL-3.0-only')
arch=('x86_64')
provides=('waka')
conflicts=('waka')
depends=('glibc' 'gcc-libs' 'pacman')
source=("waka-$pkgver-x86_64.tar.gz::https://github.com/Shisones/Waka/releases/download/v$pkgver/waka-$pkgver-x86_64.tar.gz")
sha256sums=('67d2c367038b5eb77859e133e2dbb361007badedc8004b296aeac242bd5a73d9')

package() {
    install -Dm755 "$srcdir/waka" "$pkgdir/usr/bin/waka"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/waka.bash" "$pkgdir/usr/share/bash-completion/completions/waka"
    install -Dm644 "$srcdir/_waka" "$pkgdir/usr/share/zsh/site-functions/_waka"
    install -Dm644 "$srcdir/waka.fish" "$pkgdir/usr/share/fish/vendor_completions.d/waka.fish"
    install -Dm644 "$srcdir/waka.1" "$pkgdir/usr/share/man/man1/waka.1"
}
