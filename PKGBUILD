# Maintainer: hyperpuncher
pkgname=yoink-bin
pkgver=0.2.0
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
sha256sums_x86_64=('5d460579a5deabebdddaa43d2708760f0f29e40be2f8fef2e7af1aa478546549')
sha256sums_aarch64=('f679a5fcc8a1df5fdc750d6388cfeba86ae121209fefa9a4447f7741c5ad23e8')

package() {
	cd "$srcdir"
	install -Dm755 yoink "$pkgdir/usr/bin/yoink"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
