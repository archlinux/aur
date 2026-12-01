# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: shell safety bash zsh fish dangerous-commands

pkgname=shellfirm-bin
_pkgname=shellfirm
pkgver=0.4.3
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
sha256sums=('9ee0efe406a48bfd0ff6c256b2b9336474d9025607a3d57b9ed77990544816d2')
sha256sums_x86_64=('62d906b0607e901a2a7d027b1b08d22a2842cd2b03ee143c937d95e6d6d0a5ac')
sha256sums_aarch64=('343733e41b65a9f30d8e0149569db489e545e57e8612db9a0319c21dc0948a71')

package() {
    install -Dm755 "$srcdir/$_pkgname-v$pkgver-$CARCH-linux/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

    cd "$srcdir/$_pkgname-$pkgver"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
    cp -r docs/. "$pkgdir/usr/share/doc/$_pkgname/"
}
