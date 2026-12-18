# Maintainer: hyperpuncher

pkgname=rift-clipboard-bin
pkgver=0.4.0
pkgrel=1
pkgdesc='Lightweight multi-format clipboard manager for Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/rift'
license=('MIT')
depends=('glibc')
install=rift.install
provides=("rift-clipboard=$pkgver" "rift=$pkgver")
conflicts=('rift-clipboard' 'rift')
options=('!strip' '!debug')
source_x86_64=("$pkgname-$pkgver-linux-x64.tar.gz::$url/releases/download/v$pkgver/rift-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-linux-arm64.tar.gz::$url/releases/download/v$pkgver/rift-linux-arm64.tar.gz")
sha256sums_x86_64=('bc7416f437cd8c27f9391c00590a0056a038a8aed9b6b62f91d216f8e38f41b7')
sha256sums_aarch64=('2eb43500ffce78adddc3e12d4f458372dab2ac7e1e2fc19a991bb5d83a103cb1')

package() {
	install -Dm755 rift "$pkgdir/usr/bin/rift"
	install -Dm644 rift.service "$pkgdir/usr/lib/systemd/user/rift.service"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
