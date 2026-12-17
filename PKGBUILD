# Maintainer: Feeeeddmmmeee <disfigured.catacombs@proton.me>
pkgname='tempest'
pkgver=1.0.0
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
conflicts=('tempest-git' 'python-tempest')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Feeeeddmmmeee/tempest/archive/v${pkgver}.tar.gz")
sha256sums=('188a7dfb0f20705f04e51fc5278ce8473db039e89936ef37bd098d4ad4adafd1')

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
