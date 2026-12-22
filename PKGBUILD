# Maintainer: hyperpuncher
pkgname=yoink-bin
pkgver=0.4.0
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
sha256sums_x86_64=('95a0b5005e99f1628646d4b4949934b3ede18643a2dd9a569dd99e12f6f841e7')
sha256sums_aarch64=('06adac6a74fd685edde9c61bb30fc5845f53c024e791706512d13fd3ef010f84')

package() {
	cd "$srcdir"
	install -Dm755 yoink "$pkgdir/usr/bin/yoink"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
