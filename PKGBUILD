# Maintainer: Manuel Hüsers <aur@huesers.de>
# Contributor: Brad Erhart <tocusso underscore malty at aleeas dot com>

pkgname='gvisor-bin'
_pkgbin='runsc'
_pkgshim='containerd-shim-runsc-v1'
pkgver=20261123.1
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
sha512sums_x86_64=('e8ed92b5a4287c33b03803cd936a68b094b3206e3f09e5d862d7aba7a9b1404b5511b8da59282d26171fe21e4ed63b5a266182ab03de088b923c467fb56eafdd')
sha512sums_aarch64=('2d3ebf8d9b819dd8155eca685e70ec60184770369cd49fd6c77913f74cc246f9e8b1168a1e699c5aea1b38e2cbf2e22c0ec22f1d490b1e6db3bca5c4838d30cc')

package() {
	install -Dm755 "$_pkgbin" "$pkgdir/usr/lib/${pkgname%-bin}/$_pkgbin"
	install -Dm755 -t "$pkgdir/usr/lib/${pkgname%-bin}/gvisor-bin" gvisor-bin/*
	install -Dm755 "$_pkgshim" "$pkgdir/usr/bin/$_pkgshim"
	ln -s "../lib/${pkgname%-bin}/$_pkgbin" "$pkgdir/usr/bin/$_pkgbin"
}
