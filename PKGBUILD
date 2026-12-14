# Maintainer: Amine Chniti <emin.chniti@esprit.tn>
pkgname=shakedown-cli
pkgver=0.4.0
pkgrel=1
pkgdesc="Migration rehearsal for databases"
arch=('x86_64' 'aarch64')
url="https://github.com/mAmineChniti/shakedown"
license=('MIT')
depends=()
source=('LICENSE')
source_x86_64=("shakedown-$pkgver::https://github.com/mAmineChniti/shakedown/releases/download/v$pkgver/shakedown_linux_amd64")
source_aarch64=("shakedown-$pkgver::https://github.com/mAmineChniti/shakedown/releases/download/v$pkgver/shakedown_linux_arm64")
sha256sums=('ada32f307add72348b36666c2453425f65950cc2e7247c527adad4ba1f0a7d29')
sha256sums_x86_64=('edd139f153ab5e37b349dc58f1e827964aaf29267be64c08ac31a8b7a4cffb5a')
sha256sums_aarch64=('6ea3e6efe116831297773ec9fef77b123173972735204d020a7b34a0aeff2b31')

package() {
	install -Dm755 "$srcdir/shakedown-$pkgver" "$pkgdir/usr/bin/shakedown"
	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}