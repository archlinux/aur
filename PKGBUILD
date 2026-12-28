# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kreq-bin
_pkgname=kreq
pkgver=1.0.0
pkgrel=1
pkgdesc="Pure-Rust GPUI API client with collections, environments, and multi-format importers (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/klpod221/kreq"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'fontconfig' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'vulkan-icd-loader')
provides=('kreq')
conflicts=('kreq')
options=('!strip')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
source=("$_pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/klpod221/kreq/v$pkgver/LICENSE")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('430be689cbc8b19b706a618d9236e5f808370c4e3b4476dc033d678fcb709f19')
sha256sums_aarch64=('676414d637355482c0f041a51e0498a226008d93f58b7c40fc98224e9b18bb42')

package() {
    install -Dm755 "$srcdir/kreq" "$pkgdir/usr/bin/kreq"
    cp -r "$srcdir/share" "$pkgdir/usr/share"
    install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
