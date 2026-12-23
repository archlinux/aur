# Maintainer: hyperpuncher
pkgname=yoink-bin
pkgver=0.4.2
pkgrel=1
pkgdesc='url > md'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/yoink'
license=('MIT')
depends=('curl' 'glibc')
provides=("yoink=$pkgver")
conflicts=('yoink')
options=('!strip')
source_x86_64=("$pkgname-$pkgver-linux-x64.tar.zst::$url/releases/download/v$pkgver/yoink-linux-x64.tar.zst")
source_aarch64=("$pkgname-$pkgver-linux-arm64.tar.zst::$url/releases/download/v$pkgver/yoink-linux-arm64.tar.zst")
sha256sums_x86_64=('99d0f8991916c4bcfec6567fd51eb6155b2d508875fd4eb67fcc0c169f67346a')
sha256sums_aarch64=('53b620d4ff89060b4e69add101ca344a9c897aa0d9fd2fbdc6f080d4c3b18662')

package() {
	cd "$srcdir"
	install -Dm755 yoink "$pkgdir/usr/bin/yoink"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
