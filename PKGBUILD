# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-frameworks-spell-check
pkgver=6.33.0
pkgrel=1
pkgdesc='Spelling framework for Qt'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-spell-check'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
)
makedepends=(
	'aspell'
	'doxygen'
	'hspell'
	'hunspell'
	'libvoikko'
	'qt6-declarative'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
)
optdepends=(
	'aspell: spell checking via aspell'
	'hspell: spell checking for Hebrew'
	'hunspell: spell checking via hunspell'
	'libvoikko: Finnish support via Voikko'
	'qt6-declarative: QML bindings'
)
provides=('sonnet')
conflicts=('sonnet')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('56bd077f4dc97cab7001a4e15a07deee90608904d9a47e4f0aaee5fe073fb44b')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
