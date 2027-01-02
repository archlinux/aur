# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Felix Yan <felixonmars@archlinux.org>

pkgname=sonic-frameworks-syntax-highlighting
pkgver=6.33.0
pkgrel=1
pkgdesc='Syntax highlighting engine for structured text and code'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-syntax-highlighting'
license=('MIT')
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
)
makedepends=(
	'doxygen'
	'qt6-declarative'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
)
optdepends=('qt6-declarative: QML bindings')
provides=('syntax-highlighting')
conflicts=('syntax-highlighting')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('3c9844428b47311356fed536dba499a3296782ac53a5a5b3297b6a6f350d0c67')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF \
		-DQRC_SYNTAX=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 $pkgname-$pkgver/LICENSES/MIT.txt -t "$pkgdir"/usr/share/licenses/$pkgname/
}
