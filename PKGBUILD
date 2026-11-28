# Maintainer: Manuel Hüsers <aur@huesers.de>
# Contributor: Brad Erhart <tocusso underscore malty at aleeas dot com>

pkgname='gvisor-bin'
_pkgbin='runsc'
_pkgshim='containerd-shim-runsc-v1'
pkgver=20261102.0
pkgrel=2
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
sha512sums_x86_64=('3c400f72be459b57b99b1c4f69be96bcd67eef3caf2078e595fc98e688b6b9a3af7802646b3dde7da8a9aba96d34f86be303e0430c7868ab2d13becdd403c0c1')
sha512sums_aarch64=('e829ca32eef36f4e960460a6dcb094d7945ab507e9bfe0275f09467ab9bfeb846528fddfd42349ad64bb4f5b02148e1065c06e573feb8f6a8b3f47efa30a7d2e')

package() {
	install -Dm755 "$_pkgbin" "$pkgdir/usr/lib/${pkgname%-bin}/$_pkgbin"
	install -Dm755 -t "$pkgdir/usr/lib/${pkgname%-bin}/gvisor-bin" gvisor-bin/*
	install -Dm755 "$_pkgshim" "$pkgdir/usr/bin/$_pkgshim"
	ln -s "../lib/${pkgname%-bin}/$_pkgbin" "$pkgdir/usr/bin/$_pkgbin"
}
