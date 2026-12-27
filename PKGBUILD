# Maintainer: Feeeeddmmmeee <disfigured.catacombs@proton.me>
pkgname='tempest'
pkgver=1.0.3
pkgrel=2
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
conflicts=('tempest-git' 'python-tempest')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Feeeeddmmmeee/tempest/archive/v${pkgver}.tar.gz")
sha256sums=('2cff38d40d192cbaa99db2f5dc7b6a01d3069072180bf0f03c12d04e28fefdc5')
options=('!debug')

build() {
	cmake -S "${pkgname}-${pkgver}" -B build \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \

	cmake --build build
}

package() {
	DESTDIR="$pkgdir/" cmake --install build
	install -Dm644 "${pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
