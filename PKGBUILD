# Maintainer : Daniel Chesters <archlinux@coin-coin.xyz>

pkgname=i3wsr-git
pkgver=3.1.2.r38.g8b2918a
pkgrel=1
pkgdesc="A small program to change the name of an i3/sway workspace based on its contents."
url="https://github.com/roosta/i3wsr"
depends=(
	'glibc'
	'libgcc'
)
optdepends=(
	'i3-wm'
	'sway'
)
makedepends=('cargo' 'git' 'python')
arch=('i686' 'x86_64')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
license=('MIT')
source=("$pkgname::git+https://github.com/roosta/i3wsr.git")
md5sums=('SKIP')

pkgver() {
	cd "$pkgname" || exit
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cd "$pkgname" || exit
	cargo build --release
}

package() {
	cd "$pkgname" || exit
	install -Dm755 "target/release/${pkgname%-git}" "$pkgdir/usr/bin/${pkgname%-git}"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
