# Maintainer: Igor Tolmachev <me@igorek.dev>
pkgname=v2rs-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="A small CLI for managing xray proxy"
arch=('x86_64')
url="https://git.igorek.dev/igorechek06/v2rs"
license=('GPL-3.0-or-later')
depends=('systemd' 'gcc-libs' 'glibc')
optdepends=(
	'xray: system xray and geo files (v2rs xray sync system, v2rs geo sync system)'
	'openresolv: resolvconf dns provider without systemd-resolved'
)
provides=("v2rs=$pkgver")
conflicts=('v2rs')
install=v2rs.install
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/linux-x86-64.tar.gz")
sha256sums_x86_64=('8567540b6ac9edd5b7fe18855a023bf7e4ed75f91b99b5f6a254386f468e5c3e')

package() {
	install -Dm755 "$srcdir/v2rs" "$pkgdir/usr/bin/v2rs"
	install -Dm644 "$srcdir/v2rs.service" "$pkgdir/usr/lib/systemd/system/v2rs.service"
}
