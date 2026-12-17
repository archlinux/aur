# Maintainer: hyperpuncher
pkgname=yoink-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='url > md cli'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/yoink'
license=('MIT')
depends=('curl' 'glibc')
provides=("yoink=$pkgver")
conflicts=('yoink')
options=('!strip')
source_x86_64=("$pkgname-$pkgver-linux-x64.tar.zst::$url/releases/download/v$pkgver/yoink-linux-x64.tar.zst")
source_aarch64=("$pkgname-$pkgver-linux-arm64.tar.zst::$url/releases/download/v$pkgver/yoink-linux-arm64.tar.zst")
sha256sums_x86_64=('373f9df422e8e0d46201464ae1fa59da6f7be0ed5640c925bee93a38a83209ec')
sha256sums_aarch64=('fc2be7045391c2250df8efd6890b57856aa85c1169f70b34f27f7a4dcb18d482')

package() {
	cd "$srcdir"
	install -Dm755 yoink "$pkgdir/usr/bin/yoink"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
