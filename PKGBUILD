# Maintainer: hyperpuncher
pkgname=yoink-bin
pkgver=0.4.4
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
sha256sums_x86_64=('d183de76d96282d39433c3702f1ea1f0a7d98ad128121fffbbf100ae492ba63c')
sha256sums_aarch64=('ed04bce4612d362977534d4c8e943abd9fe3aa25e73cbf9a0dce24ecdd67fa36')

package() {
	cd "$srcdir"
	install -Dm755 yoink "$pkgdir/usr/bin/yoink"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
