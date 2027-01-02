# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-frameworks-bookmarks-edit
pkgver=26.12.0
pkgrel=1
pkgdesc='SonicDE bookmark organizer and editor'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-bookmarks-edit'
license=(
	'BSD-2-Clause'
	'GFDL-1.2-only'
	'GPL-2.0-only'
	'LGPL-2.0-only'
)
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
	'sonic-frameworks-autocomplete'
	'sonic-frameworks-bookmarks'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-icon-themes'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-ui'
	'sonic-frameworks-text-codec'
	'sonic-frameworks-ui-components'
	'sonic-frameworks-widgets-addons'
	'sonic-frameworks-windowsystem'
	'sonic-frameworks-xml-gui'
)
makedepends=(
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-doctools'
)
provides=('keditbookmarks')
conflicts=('keditbookmarks')
groups=(
	'sonicde-applications'
	'sonicde-utilities'
)
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('13613496a42057dfafa529e3ee25813ae4bbcb3ce72f32f340e0c2d255edd79b')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build

	install -Dm644 "$pkgname-$pkgver/LICENSES/BSD-2-Clause.txt" \
		-t "$pkgdir/usr/share/licenses/$pkgname/"
}
