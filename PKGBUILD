# Maintainer: Simone Felici <felicisimone9@gmail.com>

pkgname=zournal-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="A journal app for detective games"
arch=('x86_64' 'aarch64')
url="https://github.com/SimoneFelici/Zournal"
license=('MIT')
depends=('glibc')
optdepends=('zenity: file dialog for importing projects (GTK)'
            'kdialog: file dialog for importing projects (KDE)')
provides=('zournal')
conflicts=('zournal-git')
source=("LICENSE::https://raw.githubusercontent.com/SimoneFelici/Zournal/v${pkgver}/LICENSE")
source_x86_64=("${url}/releases/download/v${pkgver}/zournal-${pkgver}-x86_64-linux.tar.xz")
source_aarch64=("${url}/releases/download/v${pkgver}/zournal-${pkgver}-aarch64-linux.tar.xz")
sha256sums=('9885da9160b87bf2913771e6cd36c53c50170b778202109e7abe0beb5965a0fc')
sha256sums_x86_64=('3c182ebd584830f7207089d2abd236ef7d7f35f2ff34d8604cc41c411458d1bf')
sha256sums_aarch64=('8ec4165ba8633e40a4c75ed3a0206f630075495c9004365c64ae6f6c0500f5f3')

package() {
	cd "$srcdir/zournal-${pkgver}-${CARCH}-linux"

	install -Dm755 zournal "$pkgdir/usr/bin/zournal"
	install -Dm644 zournal.desktop "$pkgdir/usr/share/applications/zournal.desktop"
	install -Dm644 zournal.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/zournal.png"
	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
