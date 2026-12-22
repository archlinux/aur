# Maintainer: Mahan Nasseri <mahisokhary@gmail.com>

pkgname=voidray
pkgver=1.1.0
pkgrel=1
pkgdesc="Privacy-focused multi-protocol VPN desktop client supporting sing-box and Xray-core"
arch=('x86_64')
url="https://github.com/ahbandegan/VoidRay-desktop"
license=('MIT')
depends=(
	'qt6-base'
	'qt6-declarative'
	'qt6-svg'
	'qt6-wayland'
)
optdepends=(
	'sing-box: sing-box VPN core engine'
	'xray: Xray-core VPN engine'
	'polkit: graphical administrator prompt for TUN Mode'
)
makedepends=(
	'cmake'
	'ninja'
)
source=(
	"$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
)
sha256sums=(
	'c96ca3cb0dccc6506573690deda38235b524153d1df114f50cc2081c7d35995a'
)

build() {
	cmake -S "$srcdir/VoidRay-desktop-$pkgver" -B "${srcdir}/build" -G Ninja \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DVOIDRAY_BUNDLE_QT=OFF
	cmake --build "${srcdir}/build" --target voidray
}

check() {
	cmake --build "${srcdir}/build" --target voidray_tests
	${srcdir}/build/voidray_tests
}

package() {
	DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"
}

