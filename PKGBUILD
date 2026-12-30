# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgname=fnt
pkgver=2.0
pkgrel=1
pkgdesc='The missing font manager for Linux'
arch=('any')
url='https://github.com/alexmyczko/fnt'
license=('MIT')
depends=('binutils' 'curl' 'lcdf-typetools')
optdepends=('chafa: preview fonts in the terminal'
            'timg: alternative font preview backend'
            'lolcat: colored output')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('8ae88d99ae33ca3bb5066bcc6787b6305e40a136b7816c6797d1749b0369befc')
options=('!debug')

prepare() {
	cd "$pkgname-$pkgver"
	# install the zsh completion into /usr/share, not /usr/local
	sed -i 's|ZCOMPDIR=/usr/local/share/zsh/site-functions|ZCOMPDIR=/usr/share/zsh/site-functions|' Makefile
	# the 1.9.2 tag forgot to bump the displayed version (Debian ships the
	# same fix as debian/patches/fix-version); sed rather than a patch file
	# so tags that do bump it stay buildable
	sed -i "s/^VERSION=.*/VERSION=$pkgver/" fnt
	sed -i "s|^\.TH man 1 .*|.TH man 1 \"12 Aug 2023\" \"$pkgver\" \"font downloader and manager\"|" fnt.1
}

package() {
	cd "$pkgname-$pkgver"
	DESTDIR="$pkgdir" make install

	# documentation
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

	# license
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
