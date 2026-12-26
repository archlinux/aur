# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: shell safety bash zsh fish dangerous-commands

pkgname=shellfirm-bin
_pkgname=shellfirm
pkgver=0.4.4
pkgrel=1
pkgdesc='Intercept any risky patterns (default or defined by you) and prompt you a small challenge for double verification'
arch=('x86_64' 'aarch64')
url='https://github.com/kaplanelad/shellfirm'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'openssl-3')
options=('!debug')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.xz::$url/releases/download/v$pkgver/$_pkgname-v$pkgver-x86_64-linux.tar.xz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.xz::$url/releases/download/v$pkgver/$_pkgname-v$pkgver-aarch64-linux.tar.xz")
sha256sums=('2fb9b912916d099c3bdfab5ce7f4823fa7ad36b12f2187412cac8b4d460844a6')
sha256sums_x86_64=('46b2eb4f87bce75756daaa9e2053ced3855181941b00ea55c6a63435e4eb3454')
sha256sums_aarch64=('1b46ed93780094284b64a200d8f048cd543e79f8c8435ef3bd733c27bfe15d23')

package() {
    install -Dm755 "$srcdir/$_pkgname-v$pkgver-$CARCH-linux/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

    cd "$srcdir/$_pkgname-$pkgver"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
    cp -r docs/. "$pkgdir/usr/share/doc/$_pkgname/"
}
