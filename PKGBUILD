# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-frameworks-internationalization
pkgver=6.33.0
pkgrel=1
pkgdesc='Advanced internationalization framework'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-internationalization'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'iso-codes'
	'libstdc++'
	'qt6-base'
	'qt6-declarative'
	'sonic-frameworks-logging'
)
makedepends=(
	'doxygen'
	'python'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
)
optdepends=('python: to compile .ts files')
provides=('ki18n')
conflicts=('ki18n')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('833f7132faa325822ccfbb14a79eb4488721f945b95cfeb843654c307165b383')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
