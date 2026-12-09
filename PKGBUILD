# Maintainer: Amine Chniti <emin.chniti@esprit.tn>
pkgname=shakedown-cli
pkgver=0.3.6
pkgrel=1
pkgdesc="Migration rehearsal for databases"
arch=('x86_64' 'aarch64')
url="https://github.com/mAmineChniti/shakedown"
license=('MIT')
depends=()
source=('LICENSE')
source_x86_64=("shakedown-$pkgver::https://github.com/mAmineChniti/shakedown/releases/download/v$pkgver/shakedown_linux_amd64")
source_aarch64=("shakedown-$pkgver::https://github.com/mAmineChniti/shakedown/releases/download/v$pkgver/shakedown_linux_arm64")
sha256sums=('SKIP')
sha256sums_x86_64=('SKIP')
sha256sums_aarch64=('SKIP')

package() {
	install -Dm755 "$srcdir/shakedown-$pkgver" "$pkgdir/usr/bin/shakedown"
	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}