# Maintainer: Manuel Hüsers <aur@huesers.de>
# Contributor: Brad Erhart <tocusso underscore malty at aleeas dot com>

pkgname='gvisor-bin'
_pkgbin='runsc'
_pkgshim='containerd-shim-runsc-v1'
pkgver=20261207.4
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
sha512sums_x86_64=('f28c69c5312596b0fcb828158cb95476b58178b0062372f0c0ac3081bb2597316d2341ff2659fcc2c01f89c4d9dfde2e667ca8624af903c25f79fcb8bd2c4bf8')
sha512sums_aarch64=('f614efefc88fae5f1cf120dc1889df470b2b703a33adc2a5846d29a41d9b6ead39fe56791250b133fb5a9bcda1749d3f22dfd82d91c11b0cd3d10bb7fd26b984')

package() {
	install -Dm755 "$_pkgbin" "$pkgdir/usr/lib/${pkgname%-bin}/$_pkgbin"
	install -Dm755 -t "$pkgdir/usr/lib/${pkgname%-bin}/gvisor-bin" gvisor-bin/*
	install -Dm755 "$_pkgshim" "$pkgdir/usr/bin/$_pkgshim"
	ln -s "../lib/${pkgname%-bin}/$_pkgbin" "$pkgdir/usr/bin/$_pkgbin"
}
