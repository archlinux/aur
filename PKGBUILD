# Maintainer: Manuel Hüsers <aur@huesers.de>
# Contributor: Brad Erhart <tocusso underscore malty at aleeas dot com>

pkgname='gvisor-bin'
_pkgbin='runsc'
_pkgshim='containerd-shim-runsc-v1'
pkgver=20261230.0
pkgrel=1
pkgdesc='OCI container sandbox runtime focused on security, efficiency, and ease of use'
arch=('x86_64' 'aarch64')
url='https://gvisor.dev'
license=('Apache-2.0')
optdepends=(
	'docker: Docker runtime integration'
	'containerd: containerd shim integration'
)
provides=(
	"${pkgname%-bin}"
)
conflicts=(
	"${pkgname%-bin}"
)
source_x86_64=(
	"$pkgname-x86_64-$pkgver.tar.zst::https://github.com/google/${pkgname%-bin}/releases/download/release-$pkgver/${pkgname%-bin}-x86_64.tar.zstd"
)
source_aarch64=(
	"$pkgname-aarch64-$pkgver.tar.zst::https://github.com/google/${pkgname%-bin}/releases/download/release-$pkgver/${pkgname%-bin}-aarch64.tar.zstd"
)
sha512sums_x86_64=('6f463958aa5e810876abd5e5d0bcf36e4dbfd3b9777e69c2680ce2d8e025ae90568612e07b5b901ad4fe1a72898c43023fc651ec1e050bde0bac2aefccaad9bf')
sha512sums_aarch64=('60562d919e04b60e067fc9828f3295a1c0f19a07737b14bb956bd744e688d2b2484e3d123255ba98417a1c1cc249d129996196d0505c839c94abc154212840d0')

package() {
	install -Dm755 "$_pkgbin" "$pkgdir/usr/lib/${pkgname%-bin}/$_pkgbin"
	install -Dm755 -t "$pkgdir/usr/lib/${pkgname%-bin}/gvisor-bin" gvisor-bin/*
	install -Dm755 "$_pkgshim" "$pkgdir/usr/bin/$_pkgshim"
	ln -s "../lib/${pkgname%-bin}/$_pkgbin" "$pkgdir/usr/bin/$_pkgbin"
}
