# Maintainer: futpib <futpib@gmail.com>

pkgname=ftlc-bin
pkgver=0.4.25
pkgrel=1
pkgdesc='FTLC is a fast C23 and C++23 compiler with its own runtime and library.'
arch=('x86_64' 'aarch64')
url='https://github.com/rysana-os/ftlc'
license=('MIT' 'Apache-2.0 WITH LLVM-exception')
provides=("ftlc=$pkgver")
conflicts=('ftlc')
options=('!strip' '!debug')
_release="$url/releases/download/$pkgver"
source=("ftlc-$pkgver-LICENSE::$_release/LICENSE"
        "ftlc-$pkgver-apache-2.0.txt::$_release/apache-2.0.txt")
sha256sums=('c5bb7ace7bcf5b8c29c12907ddb747d1b1ca687f2c904df1a271a2310236ac9d'
            '2397b88c94279a8b202a122e0f231bbdb8d82b520a70cdb06beabc6463e90211')
source_x86_64=("ftlc-$pkgver-x64-linux::$_release/ftlc-x64-linux")
sha256sums_x86_64=('e25c9f0607bf5edcc5347b7ca9f64c051edff881c563bbd8755e0c52fa835160')
source_aarch64=("ftlc-$pkgver-a64-linux::$_release/ftlc-a64-linux")
sha256sums_aarch64=('9f1d27e10098e6102e7d95e558757ff539cafafaebcb38f3e1cb0483f84a1eec')

prepare() {
    install -m755 "ftlc-$pkgver-"*-linux ftlc
}

check() {
    ./ftlc --version | grep -F "ftlc $pkgver "
    printf '%s\n' 'int main(void) { return 0; }' > smoke.c
    ./ftlc smoke.c -o smoke
    ./smoke
}

package() {
    install -Dm755 ftlc "$pkgdir/usr/bin/ftlc"
    install -Dm644 "ftlc-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "ftlc-$pkgver-apache-2.0.txt" "$pkgdir/usr/share/licenses/$pkgname/apache-2.0.txt"
}
