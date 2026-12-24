# Maintainer: Alexandre Bouvier <contact@amb.tf>
_pkgname=capsimage
pkgname=$_pkgname-git
pkgver=5.1.r8.g502015b
pkgrel=2
pkgdesc="SPS Decoder Library"
arch=('aarch64' 'armv7h' 'i486' 'i686' 'pentium4' 'x86_64')
url="https://www.kryoflux.com/"
license=('LicenseRef-MAME')
depends=('glibc')
makedepends=('cmake' 'git' 'libgcc' 'libstdc++')
provides=("$_pkgname=$pkgver" 'libcapsimage.so')
conflicts=("$_pkgname")
source=("$_pkgname::git+https://github.com/simonowen/capsimage.git")
b2sums=('SKIP')

pkgver() {
	cd $_pkgname
	git describe --long --tags --abbrev=7 | sed 's/[^-]*-g/r&/;s/-/./g'
}

build() {
	local options=(
		-B build
		-D CMAKE_BUILD_TYPE=Release
		-D CMAKE_CXX_FLAGS_RELEASE="-DNDEBUG"
		-D CMAKE_INSTALL_PREFIX=/usr
		-D CMAKE_POLICY_VERSION_MINIMUM=3.5
		-W no-author
	)
	cmake "${options[@]}" $_pkgname
	cmake --build build
}

package() {
	depends+=(
		'libgcc_s.so'
		'libstdc++.so'
	)

	# shellcheck disable=SC2154
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 -t "$pkgdir"/usr/share/licenses/$pkgname $_pkgname/LICENCE.txt
}
