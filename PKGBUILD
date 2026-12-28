# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kreq-bin
_pkgname=kreq
pkgver=0.2.0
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
sha256sums_x86_64=('56ec11619973f8e87652a9475b2c9efc5fecd8001fc03fbe004252b8b1aad390')
sha256sums_aarch64=('09674ae2fc5678a83fbcd7fae34715335f7f3ca8231a60ab234d6f86fc8a584e')

package() {
    install -Dm755 "$srcdir/kreq" "$pkgdir/usr/bin/kreq"
    cp -r "$srcdir/share" "$pkgdir/usr/share"
    install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
