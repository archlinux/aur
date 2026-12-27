# Maintainer: Feeeeddmmmeee <disfigured.catacombs@proton.me>
pkgname='tempest-git'
_pkgname='tempest'
pkgver=1.0.3.r3.g84f4ac1
pkgrel=1
pkgdesc="A thunderstorm simulation in your terminal!"
arch=('x86_64')
url="https://github.com/Feeeeddmmmeee/tempest"
license=('MIT')
depends=(
	'glibc'
	'libgcc'
	'libstdc++'
	'notcurses'
)
makedepends=('git' 'cmake')
provides=('tempest')
conflicts=('tempest' 'python-tempest')
source=("git+$url")
sha256sums=('SKIP')
options=('!debug')

pkgver() {
	cd "${_pkgname}"
	( set -o pipefail
	git describe --long --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
		printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
	)
}

build() {
	cmake -S "${_pkgname}" -B build \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DTEMPEST_VERSION:STRING="${pkgver}"

	cmake --build build
}

package() {
	DESTDIR="$pkgdir/" cmake --install build
	install -Dm644 "${_pkgname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
