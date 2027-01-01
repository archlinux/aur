# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: shell safety bash zsh fish dangerous-commands

pkgname=shellfirm-bin
_pkgname=shellfirm
pkgver=0.4.5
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
sha256sums=('46b6ef906cd6fc5eca8240de73701edbe6ad0b5e91c54b05110c76da7f944708')
sha256sums_x86_64=('4345ac17385b14be5ed2a575cf5aed6798ed6178eda57219d8626c4f06a8f9a2')
sha256sums_aarch64=('f3de3cd080fc3892c005ef8cd857bbe8dd9e14b2cb8493b79861d5f9dc765a9b')

package() {
    install -Dm755 "$srcdir/$_pkgname-v$pkgver-$CARCH-linux/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

    cd "$srcdir/$_pkgname-$pkgver"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
    cp -r docs/. "$pkgdir/usr/share/doc/$_pkgname/"
}
