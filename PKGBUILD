# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kbox-bin
_pkgname=kbox
pkgver=1.0.1
pkgrel=1
pkgdesc="Modern local-first desktop mail client built with Tauri v2, Vue 3, and Rust (prebuilt binary)"
arch=('x86_64')
url="https://github.com/klpod221/kbox"
license=('GPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'openssl' 'librsvg' 'glibc' 'gcc-libs')
provides=('kbox')
conflicts=('kbox')
options=('!strip')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source=("$_pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/klpod221/kbox/v$pkgver/LICENSE")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('40ed4a18400b7df1dfa0dc83aa3c9c55e30cac4fbbff4816da1ed051656d4508')

package() {
    install -Dm755 "$srcdir/kbox" "$pkgdir/usr/bin/kbox"
    cp -r "$srcdir/share" "$pkgdir/usr/share"
    install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
