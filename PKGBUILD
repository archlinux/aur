# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kreq-bin
_pkgname=kreq
pkgver=0.2.1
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
sha256sums_x86_64=('8ec2dc5cda9aa764db1586ba6c9e1207a1ededb2c8e3d45fdc235cbd3239fe96')
sha256sums_aarch64=('dc03a34d36ace783dc996819cfe541cee479135d41a98b2ac90cb6ae5475e539')

package() {
    install -Dm755 "$srcdir/kreq" "$pkgdir/usr/bin/kreq"
    cp -r "$srcdir/share" "$pkgdir/usr/share"
    install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
