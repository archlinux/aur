# Maintainer: hyperpuncher
pkgname=yoink-bin
pkgver=0.4.1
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
sha256sums_x86_64=('c49d0b56c5d6b00e05b7e5375a7a8bbc8d3570f2a7242eeb5e0afdfda6325477')
sha256sums_aarch64=('b74432a0a620bc6a1b2e22626c63356709197239a97c0c5d9a3e547f356028c6')

package() {
	cd "$srcdir"
	install -Dm755 yoink "$pkgdir/usr/bin/yoink"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
