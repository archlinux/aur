# Maintainer: Simone Felici <felicisimone9@gmail.com>

pkgname=zournal-bin
pkgver=1.2.1
pkgrel=2
pkgdesc="A journal app for detective games"
arch=('x86_64' 'aarch64')
url="https://github.com/SimoneFelici/Zournal"
license=('MIT')
provides=('zournal')
conflicts=('zournal-git')
source=("LICENSE::https://raw.githubusercontent.com/SimoneFelici/Zournal/v${pkgver}/LICENSE")
source_x86_64=("${url}/releases/download/v${pkgver}/zournal-${pkgver}-x86_64-linux.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/zournal-${pkgver}-aarch64-linux.tar.gz")
sha256sums=('9885da9160b87bf2913771e6cd36c53c50170b778202109e7abe0beb5965a0fc')
sha256sums_x86_64=('dec051918ce4390650ebec1a14edd1c9af678a022cdbc641af1f23f146c317d3')
sha256sums_aarch64=('e2f0bf4cebf0d9c54016f693af961b36ebb49fafea1a07aa6165036b2f6d567a')

package() {
	cd "$srcdir/zournal-${pkgver}-${CARCH}-linux"

	install -Dm755 zournal "$pkgdir/usr/bin/zournal"
	install -Dm644 zournal.desktop "$pkgdir/usr/share/applications/zournal.desktop"
	install -Dm644 zournal.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/zournal.png"
	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
