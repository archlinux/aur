# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kerminal-bin
_pkgname=kerminal
pkgver=3.0.1
pkgrel=1
pkgdesc="GPU-accelerated terminal emulator and SSH manager with multi-device sync (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/klpod221/kerminal"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'openssl' 'fontconfig' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'vulkan-icd-loader')
optdepends=('ttf-firacode-nerd: recommended default terminal font')
provides=('kerminal')
conflicts=('kerminal')
options=('!strip')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
source=("$_pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/klpod221/kerminal/v$pkgver/LICENSE")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('925049b59739b83a25144bc5aae983c56fc5d77414ae2ca8aa365393638a3a42')
sha256sums_aarch64=('9add7440f189bff3b47827e1bc18b23b434cd286271dbdc7e89c3978f46c249f')

package() {
    install -Dm755 "$srcdir/kerminal" "$pkgdir/usr/bin/kerminal"
    cp -r "$srcdir/share" "$pkgdir/usr/share"
    install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
